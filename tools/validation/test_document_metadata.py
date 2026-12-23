"""Shared header compatibility, schema rejection, and live rollout coverage."""
import hashlib
import json
import re
import subprocess
from pathlib import Path

import jsonschema
import pytest
import yaml

ROOT = Path(__file__).resolve().parents[2]
SCHEMA = json.loads((ROOT / 'docs/document-metadata.schema.json').read_text())
VALIDATOR = jsonschema.Draft202012Validator(SCHEMA)
HISTORICAL_MANUAL = ROOT / 'docs/alignment-manual/Project_Management_for_Human_Agent_Teams_Consolidated_v9.md'


def documents():
    return [ROOT / 'AGENTS.md', ROOT / 'init-prompt.md',
            *sorted((ROOT / 'agents').glob('AGENT_*.md')),
            *sorted((ROOT / 'tools').rglob('README.md')),
            *sorted(p for p in (ROOT / 'docs').rglob('*.md') if p != HISTORICAL_MANUAL),
            *sorted((ROOT / 'skills').glob('*/SKILL.md'))]


def header(path):
    lines = path.read_text().splitlines()
    assert lines[0] == '---', path
    return yaml.safe_load('\n'.join(lines[1:lines.index('---', 1)]))


@pytest.mark.parametrize('path', documents(), ids=lambda p: str(p.relative_to(ROOT)))
def test_live_document_header(path):
    VALIDATOR.validate(header(path))


def test_decomposition_packages_ship_the_same_method():
    skills = ROOT / "skills"
    source = skills / "software-decomp/resources/method.md"
    copy = skills / "project-decomp/resources/method.md"
    assert source.read_bytes() == copy.read_bytes()


def check_local_link(document, reference):
    path, _, fragment = reference.partition('#')
    target = (document.parent / path).resolve() if path else document
    assert target.is_relative_to(ROOT), (document, reference)
    if path.endswith('/') and not fragment:
        assert target.is_dir(), (document, reference)
        return
    assert target.is_file(), (document, reference)
    if fragment:
        text = target.read_text()
        headings = re.findall(r"^#{1,6} (.+)$", text, re.MULTILINE)
        ids = {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings}
        assert fragment in ids or f'id="{fragment}"' in text, (document, reference)


def test_standing_entry_reaches_role_and_method_sources():
    """DEL-01-01 AC-003 and DEL-02-01 AC-008. Named roles and required methods resolve."""
    entry = (ROOT / 'AGENTS.md').read_text()
    roles = json.loads((ROOT / 'agents/registry.json').read_text())['roles']
    assert set(re.findall(r'`([A-Z][A-Z_]+)`', entry)) == set(roles)
    for role, spec in roles.items():
        assert spec['instruction'] == f'agents/AGENT_{role}.md'
        assert (ROOT / spec['instruction']).is_file()

    skills = {m['name']: m for m in json.loads((ROOT / 'skills/index.json').read_text())['methods']}
    required = {'bounded-reconciliation', 'create-skill', 'reflect-on-work', 'conduct-independent-review'}
    assert required <= set(re.findall(r'`([a-z]+(?:-[a-z]+)+)`', entry))
    for name in required:
        assert skills[name]['path'] == f'skills/{name}/SKILL.md'
        assert (ROOT / skills[name]['path']).is_file()


def test_shared_agent_entry_and_role_reach_the_same_framework():
    """DEL-02-01 AC-008. A project adopting the passage gets the Library's orientation."""
    entry = (ROOT / 'AGENTS.md').read_text()
    template = (ROOT / 'skills/project-setup/resources/project-entry.md').read_text()

    def section(text, heading):
        return re.split(r'\n(?:## |```\n)', text.split(f'## {heading}\n', 1)[1], maxsplit=1)[0].strip()

    passage = section(template, 'How agents are organised')
    assert section(entry, 'How agents are organised') == passage
    assert section(entry, 'Before you finish') == section(template, 'Before you finish')
    framework = 'docs/thesis/CHIRALITY_FRAMEWORK.md'
    assert f'`{framework}`' in passage
    role = ROOT / 'agents/AGENT_HELP_HUMAN.md'
    assert f'](../{framework})' in role.read_text()
    check_local_link(role, '../' + framework)


def test_readme_commands_show_what_removing_a_worktree_loses(tmp_path):
    """DEL-02-01 REQ-003. Git removes ignored files and commits on no branch without a word."""
    text = (ROOT / 'README.md').read_text().split('Look for those first, from inside the worktree:\n', 1)[1]
    commands = text.split('```sh\n', 1)[1].split('```', 1)[0].splitlines()

    def git(folder, *args):
        identity = ('-c', 'user.name=Test', '-c', 'user.email=test@example.invalid')
        return subprocess.run(['git', *identity, *args], cwd=folder, check=True, capture_output=True, text=True).stdout

    repo, tree = tmp_path / 'repo', tmp_path / 'tree'
    repo.mkdir()
    git(repo, 'init', '-q')
    (repo / '.gitignore').write_text('*.local\n')
    git(repo, 'add', '.')
    git(repo, 'commit', '-qm', 'first')
    git(repo, 'worktree', 'add', '-q', '--detach', str(tree))
    git(tree, 'commit', '-q', '--allow-empty', '-m', 'left behind')
    git(tree, 'reset', '-q', '--hard', 'HEAD~1')
    git(tree, 'commit', '-q', '--allow-empty', '-m', 'at the head')
    (tree / 'readings.local').write_text('only copy')
    status, log, reflog = (git(tree, *command.split()[1:]) for command in commands)
    assert 'readings.local' in status
    assert 'at the head' in log and 'left behind' not in log
    assert 'left behind' in reflog
    git(repo, 'worktree', 'remove', str(tree))
    assert not tree.exists()


def test_documented_library_commands_leave_no_cache_files():
    """DEL-03-01 AC-004. Without -B Python writes __pycache__ into the Library a project runs from."""
    command = re.compile(r'\bpython3?[\d.]*((?:\s+-[A-Za-z]+)*?)\s+(-m\s+tools\.[\w.]+|[^\s`"]*\.py\b)')

    def library_tool(target):
        if target.startswith('-m'):
            module = ROOT / target.split()[1].replace('.', '/')
            return module.is_dir() or module.with_suffix('.py').is_file()
        if '/' not in target:
            return any(ROOT.glob(f'tools/*/{target}'))
        return 'tools/' in target and (ROOT / 'tools' / target.split('tools/', 1)[1]).is_file()

    docs = [*ROOT.glob('*.md'), *(p for d in ('agents', 'docs', 'skills', 'tools') for p in (ROOT / d).rglob('*.md'))]
    found = [(str(doc.relative_to(ROOT)), options, target) for doc in docs
             for options, target in command.findall(doc.read_text()) if library_tool(target)]
    assert {'tools/deliverables/README.md', 'skills/project-setup/resources/current-project.md',
            'skills/compare-library-derivations/SKILL.md', 'tools/REGISTRY.md'} <= {doc for doc, _, _ in found}
    assert not [entry for entry in found if 'B' not in entry[1]]


def test_standing_routes_and_maintained_citations():
    """DEL-01-01 AC-003. Follow entry links and citations of the sections that moved."""
    entry = (ROOT / 'AGENTS.md').read_text()
    assert '## Working cycle' in entry.splitlines(), 'DEL-01-01 REQ-003 preserves this named heading'
    for rel in (
        'AGENTS.md', 'README.md', 'tools/deliverables/README.md', 'tools/validation/README.md',
        'skills/README.md', 'skills/project-setup/resources/project-entry.md',
        'skills/software-activation/resources/project-controls.md', 'skills/bounded-reconciliation/SKILL.md',
    ):
        doc = ROOT / rel
        for ref in re.findall(r'\]\((?![a-z]+:)([^)\s]+)\)', doc.read_text()):
            check_local_link(doc, ref)
    for doc in [*documents(), *ROOT.glob('execution/PKG-*/DEL-*/ScopeOfWork.md')]:
        for ref in re.findall(r'\]\(((?:\.\./)*AGENTS\.md#[\w-]+)\)', doc.read_text()):
            check_local_link(doc, ref)


def test_maintained_book_reaches_the_same_method_sources_in_both_editions():
    """DEL-04-02 VER-007. A correct rendering can still point to a removed method."""
    book = ROOT / "docs/alignment-manual/Chirality_in_Practice_Edition_3.md"
    links = re.findall(r"\]\((\.\./\.\./[^)]+)\)", book.read_text())
    rendered = re.findall(r'href="(\.\./\.\./[^"]+)"', book.with_suffix(".html").read_text())
    assert rendered == links
    assert any(link.startswith("../../skills/") for link in links)
    for link in links:
        check_local_link(book, link)


@pytest.mark.parametrize('stem', [
    'docs/alignment-manual/Chirality_in_Practice_Edition_4_Excerpt',
    'docs/human-team-courses/extended-agency/course-01',
    'docs/human-team-courses/extended-agency/instructor-guide',
])
def test_extended_agency_reading_matches_source_and_reaches_its_companions(stem):
    """IF-20. A reader can follow the same cases and teaching links from either format."""
    source = ROOT / (stem + '.md')
    page = source.with_suffix('.html')
    html = page.read_text()
    digest = hashlib.sha256(source.read_bytes()).hexdigest()
    assert f'<meta name="source-sha256" content="{digest}">' in html
    body = html.split('<!-- BEGIN MARKDOWN CONTENT -->')[1].split('<!-- END MARKDOWN CONTENT -->')[0]
    links = re.findall(r'\]\(([^)]+)\)', source.read_text())
    assert links and re.findall(r'href="([^"]+)"', body) == links
    for link in links:
        if not link.startswith(('https://', 'http://')):
            check_local_link(source, link)
            check_local_link(page, link)


def test_metadata_schema_is_valid_and_extensions_survive():
    jsonschema.Draft202012Validator.check_schema(SCHEMA)
    data = header(ROOT / 'AGENTS.md')
    data['metadata']['applicability'] = 'Authorized project maintenance'
    data['metadata']['category'] = 'Entry'
    data['allowed-tools'] = 'Read'
    VALIDATOR.validate(data)


@pytest.mark.parametrize('field', ['status', 'date', 'revision'])
@pytest.mark.parametrize('nested', [False, True])
def test_history_fields_are_rejected(field, nested):
    data = header(ROOT / 'AGENTS.md')
    (data['metadata'] if nested else data)[field] = 'current'
    with pytest.raises(jsonschema.ValidationError):
        VALIDATOR.validate(data)


@pytest.mark.parametrize('change', [
    {'name': 'HELP_HUMAN'}, {'description': ''}, {'description': 'two\nlines'},
    {'description': 'trailing\n'}, {'metadata': {'kind': 'accepted', 'surface': 'role'}},
    {'metadata': {'kind': 'instruction', 'surface': 'session'}},
    {'metadata': {'surface': 'role'}},
])
def test_invalid_metadata_is_rejected(change):
    data = header(ROOT / 'AGENTS.md')
    data.update(change)
    with pytest.raises(jsonschema.ValidationError):
        VALIDATOR.validate(data)


def test_bootstrap_wrapper_and_claude_entry_are_preserved():
    text = (ROOT / 'init-prompt.md').read_text()
    assert text.index('\n---\n') < text.index('<init-prompt>')
    assert text.count('<init-prompt>') == text.count('</init-prompt>') == 1
    assert (ROOT / 'CLAUDE.md').read_text() == '@AGENTS.md\n'


@pytest.mark.parametrize('edition', ['library-v5.0.0', 'library-v5.0.1'])
def test_adapted_project_header_records_source_and_reconciled_library_edition(edition):
    data = header(ROOT / 'AGENTS.md')
    data['metadata']['upstream'] = {
        'source': 'skills/project-setup/resources/project-entry.md',
        'edition': edition,
    }
    data['metadata']['applicability'] = 'Project-specific entry instructions'
    VALIDATOR.validate(data)


@pytest.mark.parametrize('upstream', [
    None, 'library-v5.0.1', {},
    {'source': 'skills/project-setup/resources/project-entry.md'},
    {'edition': 'library-v5.0.1'},
    {'source': '', 'edition': 'library-v5.0.1'},
    {'source': ' \t', 'edition': 'library-v5.0.1'},
    {'source': 'skills/source.md\n', 'edition': 'library-v5.0.1'},
    {'source': 'skills/source.md', 'edition': 'latest'},
    {'source': 'skills/source.md', 'edition': '3.3.0'},
    {'source': 'skills/source.md', 'edition': 'library-v5.0.1\n'},
    {'source': 'skills/source.md', 'edition': 3.3},
    {'source': 'skills/source.md', 'edition': 'library-v5.0.1', 'revision': 'local'},
    {'source': 'skills/source.md', 'edition': 'library-v5.0.1', 'version': 'local'},
])
def test_incomplete_or_malformed_reconciliation_claim_is_rejected(upstream):
    data = header(ROOT / 'AGENTS.md')
    data['metadata']['upstream'] = upstream
    with pytest.raises(jsonschema.ValidationError):
        VALIDATOR.validate(data)


@pytest.mark.parametrize("change", [
    {"allowed-tools": "Read"},
    {"metadata": {"kind": "instruction", "surface": "skill", "upstream": {"source": "a", "edition": "library-v5.0.0"}}},
    {"metadata": {"kind": "instruction", "surface": "skill", "nested": ["example"]}},
    {"metadata": {"kind": "instruction", "surface": "workflow"}},
])
def test_skill_headers_reject_old_surfaces_preapproval_and_structured_values(change):
    data = header(ROOT / "skills/project-setup/SKILL.md")
    data.update(change)
    with pytest.raises(jsonschema.ValidationError):
        VALIDATOR.validate(data)
