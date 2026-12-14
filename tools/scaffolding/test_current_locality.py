"""Exercise the current setup path without manufacturing lifecycle records."""
import concurrent.futures
import json
import os
from pathlib import Path
import subprocess
import sys

import pytest
import yaml

HERE = Path(__file__).resolve().parent
CHECK = HERE.parent / 'validation/check_min_viable_fileset.sh'
PACKAGE = HERE / 'scaffold_package.sh'
DELIVERABLE = HERE / 'scaffold_deliverable.sh'
VALIDATOR = HERE.parent / 'scope_of_work/validate_scope_of_work.py'


@pytest.fixture(autouse=True)
def monitor_writes(tmp_path_factory, monkeypatch):
    # Observe the real command, including failed mkdir calls and temporary
    # files removed before a tree comparison. Positive runs exercise the hook.
    probe = tmp_path_factory.mktemp("write-probe")
    (probe / "sitecustomize.py").write_text("""
import os
import sys

def observe(event, args):
    if event == "open":
        if not args[2] & (os.O_CREAT | os.O_WRONLY | os.O_RDWR | os.O_TRUNC):
            return
    elif event not in {"os.mkdir", "os.link", "os.remove", "os.rmdir", "os.rename",
                       "os.symlink", "os.truncate", "os.chmod", "os.utime"}:
        return
    print("WRITE:", event, args, file=sys.stderr)

sys.addaudithook(observe)
print("Observing writes", file=sys.stderr)
""")
    monkeypatch.setenv("PYTHONPATH", str(probe) + os.pathsep + os.environ.get("PYTHONPATH", ""))
    monkeypatch.setenv("PYTHONDONTWRITEBYTECODE", "1")


def tree(root):
    return {
        p.relative_to(root): (p.lstat().st_mode, p.lstat().st_mtime_ns,
                              p.readlink() if p.is_symlink() else p.read_bytes() if p.is_file() else None)
        for p in root.rglob('*')
    }


def run(tool, *args, concurrent=False):
    result = subprocess.run(['zsh', str(tool), '--current', *map(str, args)],
                            capture_output=True, text=True,
                            env=dict(os.environ, PYTHON=sys.executable))
    if 'creation is unsupported' not in result.stderr:
        assert 'Observing writes' in result.stderr, result
    if result.returncode or tool == CHECK or (not concurrent and 'CREATED_PATH:' not in result.stdout):
        assert 'WRITE:' not in result.stderr, result.stderr
    elif tool == PACKAGE:
        assert 'WRITE: os.mkdir' in result.stderr
    return result


@pytest.mark.parametrize("populated", [False, True])
def test_current_adds_only_missing_paths_once(tmp_path, populated):
    package = tmp_path / "PKG-123"
    folder = package / "DEL-123-056"
    declaration = folder / "deliverable.yaml"
    if populated:
        folder.mkdir(parents=True)
        (folder / "empty").touch()
        (folder / "Work").mkdir()
        (folder / "Work" / "draft").write_bytes(b"earlier work")
        (folder / "ScopeOfWork.md").write_text(
            "---\nschema: chirality-deliverable-sow/v1\npackage_id: PKG-123\ndeliverable_id: DEL-123-056\n---\n"
        )
    for tool, parent, identity, additions in [
        (PACKAGE, tmp_path, package.name, [] if populated else [package]),
        (DELIVERABLE, package, folder.name + "_Source", [declaration] if populated else [folder, declaration]),
    ]:
        for expected in (additions, []):
            before = tree(tmp_path)
            result = run(tool, parent, identity, "Accepted name")
            assert result.returncode == 0, result.stderr
            assert [line for line in result.stdout.splitlines() if line.startswith("CREATED_PATH:")] == [
                f"CREATED_PATH: {p}" for p in expected
            ]
            after = tree(tmp_path)
            assert after.keys() - before.keys() == {p.relative_to(tmp_path) for p in expected}
            for path, previous in before.items():
                if tmp_path / path in {p.parent for p in expected}:
                    continue  # Adding a child can change the parent's mtime.
                assert after[path] == previous
    assert yaml.safe_load(declaration.read_text()) == {
        "id": "DEL-123-056", "name": "Accepted name", "needs": [],
    }


def prepare(root):
    result = run(HERE/'scaffold_package.sh', root, 'PKG-01', 'Accepted package')
    assert result.returncode == 0, result.stderr
    result = run(HERE/'scaffold_deliverable.sh', root/'PKG-01',
                 'DEL-01-02_accepted-name', 'A name: with / source punctuation')
    assert result.returncode == 0, result.stderr
    return root/'PKG-01/DEL-01-02'


def scope(folder, **overrides):
    fields = dict(schema='chirality-deliverable-sow/v1', deliverable_id='DEL-01-02',
                  package_id='PKG-01')
    fields.update(overrides)
    (folder/'ScopeOfWork.md').write_text('---\n'+yaml.safe_dump(fields)+'---\n', encoding='utf-8')


def test_current_preparation_authoring_boundary_and_preservation(tmp_path):
    folder = prepare(tmp_path)
    assert {p.name for p in tmp_path.iterdir()} == {'PKG-01'}
    assert {p.name for p in folder.iterdir()} == {'deliverable.yaml'}
    data = yaml.safe_load((folder/'deliverable.yaml').read_text())
    assert data == {'id': 'DEL-01-02', 'name': 'A name: with / source punctuation', 'needs': []}
    assert run(CHECK, '--prepared', folder, 'DEL-01-02_accepted-name').returncode == 0
    assert run(CHECK, folder).returncode == 1  # Production contract still absent.
    scope(folder)
    assert run(CHECK, folder, 'DEL-01-02').returncode == 0
    # Existing content in a subfolder, such as a consumer's Work/, is tolerated and untouched.
    (folder/'Work').mkdir()
    (folder/'Work/current.md').write_text('existing reasoning\n')
    data['needs'] = [{'from': 'unknown', 'condition': 'usable input for this case'}]
    (folder/'deliverable.yaml').write_text(yaml.safe_dump(data))
    before = {p.relative_to(folder): (p.read_bytes(), p.stat().st_mtime_ns)
              for p in folder.rglob('*') if p.is_file()}
    result = run(HERE/'scaffold_deliverable.sh', folder.parent, 'DEL-01-02', 'Other label')
    assert result.returncode == 0, result.stderr
    assert 'CREATED_PATH:' not in result.stdout
    assert before == {p.relative_to(folder): (p.read_bytes(), p.stat().st_mtime_ns)
                      for p in folder.rglob('*') if p.is_file()}
    assert not (folder/'_STATUS.md').exists()


@pytest.mark.parametrize('name', ['deliverable.yaml', 'ScopeOfWork.md'])
def test_current_refuses_symlink_resources_without_writing_through_them(tmp_path, name):
    folder = prepare(tmp_path)
    external = tmp_path/'outside'
    external.write_text('id: DEL-01-02\nneeds: []\n')
    (folder/name).unlink(missing_ok=True)
    (folder/name).symlink_to(external)
    before = external.stat().st_mtime_ns
    result = run(HERE/'scaffold_deliverable.sh', folder.parent, 'DEL-01-02', 'Name')
    assert result.returncode != 0
    assert 'CREATED_PATH:' not in result.stdout
    assert external.stat().st_mtime_ns == before
    assert run(CHECK, '--prepared', folder).returncode != 0


@pytest.mark.parametrize('level', ['package', 'deliverable'])
def test_current_refuses_symlink_localities(tmp_path, level):
    outside = tmp_path/'outside'; outside.mkdir()
    if level == 'package':
        (tmp_path/'PKG-01').symlink_to(outside, target_is_directory=True)
        result = run(HERE/'scaffold_package.sh', tmp_path, 'PKG-01', 'Name')
    else:
        package = tmp_path/'PKG-01'; package.mkdir()
        (package/'DEL-01-02').symlink_to(outside, target_is_directory=True)
        result = run(HERE/'scaffold_deliverable.sh', package, 'DEL-01-02', 'Name')
        assert run(CHECK, '--prepared', package/'DEL-01-02').returncode != 0
    assert result.returncode != 0
    assert list(outside.iterdir()) == []


@pytest.mark.parametrize('contents,reason', [
    ('', 'expected a stable'),
    ('id: DEL-02-02\nname: Name\nneeds: []\n', 'disagrees'),
    ('id: DEL-01-02\nid: DEL-01-02\nneeds: []\n', 'duplicate'),
    ('id: DEL-01-02\nneeds: invalid\n', 'needs must be a list'),
    ('id: DEL-01-02\nneeds: []\n', 'name'),
    ('id: DEL-01-02\nname: " "\nneeds: []\n', 'name'),
])
def test_current_rejects_conflicting_or_empty_existing_declaration(tmp_path, contents, reason):
    package = tmp_path/'PKG-01'; folder=package/'DEL-01-02'; folder.mkdir(parents=True)
    (folder/'deliverable.yaml').write_text(contents)
    before = tree(tmp_path)
    result = run(DELIVERABLE, package, 'DEL-01-02', 'Name')
    assert result.returncode == 2 and reason in result.stderr
    assert tree(tmp_path) == before
    result = run(CHECK, '--prepared', folder)
    assert result.returncode == 1 and reason in result.stderr
    assert tree(tmp_path) == before


@pytest.mark.parametrize('fields', [{'deliverable_id': 'DEL-01-03'},
                                  {'package_id': 'PKG-02'}, {'schema': 'other'}])
def test_current_checks_scope_identity_and_preserves_disagreement(tmp_path, fields):
    folder = prepare(tmp_path); scope(folder, **fields)
    before = (folder/'ScopeOfWork.md').read_bytes()
    assert run(CHECK, folder).returncode == 1
    assert run(HERE/'scaffold_deliverable.sh', folder.parent, 'DEL-01-02', 'Name').returncode != 0
    assert (folder/'ScopeOfWork.md').read_bytes() == before


def test_current_rejects_wrong_package_invalid_id_and_unsupported_options(tmp_path):
    package = tmp_path/'PKG-01'; package.mkdir()
    for identity in ['DEL-02-01', '../../outside', 'KTY-01-01']:
        assert run(HERE/'scaffold_deliverable.sh', package, identity, 'Name').returncode != 0
    assert run(HERE/'scaffold_deliverable.sh', package, 'DEL-01-02', 'Name', '--memory').returncode != 0
    assert not list(package.iterdir())
    assert run(HERE/'scaffold_package.sh', tmp_path, '../outside', 'Name').returncode != 0


def test_current_concurrent_preparation_is_idempotent(tmp_path):
    package = tmp_path/'PKG-01'; package.mkdir()
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
        results = list(pool.map(lambda _: run(DELIVERABLE, package, 'DEL-01-02', 'Name',
                                             concurrent=True), range(2)))
    assert all(r.returncode == 0 for r in results), [(r.stdout,r.stderr) for r in results]
    folder=package/'DEL-01-02'
    assert run(CHECK, '--prepared', folder, 'DEL-01-02').returncode == 0
    assert run(CHECK, '--prepared', folder, 'DEL-01-03').returncode == 1
    assert {p.name for p in folder.iterdir()} == {'deliverable.yaml'}


def test_current_authored_contract_uses_real_validator_without_status(tmp_path):
    folder = prepare(tmp_path)
    text = '''---
schema: chirality-deliverable-sow/v1
deliverable_id: DEL-01-02
package_id: PKG-01
decomposition_basis: execution/_Decomposition/fixture.md
project_scope_refs: [SOW-001]
package_objective_refs: [OBJ-001]
---
# A current contract fixture

## Purpose and Objective Traceability
Test the current authoring and verification path.

## Deliverable Definition — Ontology
- **OUT-001** — A source-grounded fixture supporting SOW-001 and OBJ-001.

## Completion and Reliance Basis — Epistemology
- **AC-001** — The fixture has a usable declared result.

## Production and Verification Method — Praxeology
- **VER-001** — Inspect the fixture result and its declared sources.

## Governing Values and Decisions — Axiology
This synthetic case asserts no human acceptance or production readiness.

## Output and Evaluation Matrix
| Output | Objective refs | Requirement/claim refs | Acceptance refs | Verification refs | Evidence expectation |
|---|---|---|---|---|---|
| OUT-001 | SOW-001, OBJ-001 | OUT-001 | AC-001 | VER-001 | Inspectable result |
'''
    for value, valid in [('PKG-01', True), ('"PKG-01"', True), ('PKG-01 # comment', False), ('PKG-02', False)]:
        (folder/'ScopeOfWork.md').write_text(text.replace('package_id: PKG-01', 'package_id: ' + value))
        before = tree(tmp_path)
        for stage in (['--prepared'], []):
            assert run(CHECK, *stage, folder, 'DEL-01-02').returncode == (0 if valid else 1)
        assert run(DELIVERABLE, folder.parent, folder.name, 'Name').returncode == (0 if valid else 2)
        result = subprocess.run([sys.executable, VALIDATOR, folder, '--json'], capture_output=True, text=True)
        assert result.returncode == (0 if valid else 1), result.stdout + result.stderr
        assert json.loads(result.stdout)['format'] == ('SOW_V1' if valid else 'INVALID')
        assert 'WRITE:' not in result.stderr
        assert tree(tmp_path) == before
    assert not (folder/'_STATUS.md').exists()
    assert {p.name for p in folder.iterdir()} == {'ScopeOfWork.md','deliverable.yaml'}


@pytest.mark.parametrize("component", ["execution", "PKG-01", "DEL-01-02", "deliverable.yaml", "ScopeOfWork.md"])
@pytest.mark.parametrize("obstacle", ["wrong type", "link", "dangling"])
def test_occupied_path_never_triggers_a_write(tmp_path, component, obstacle):
    root = tmp_path / "execution"
    package = root / "PKG-01"
    folder = package / "DEL-01-02"
    path = next(p for p in (root, package, folder, folder / "deliverable.yaml", folder / "ScopeOfWork.md")
                if p.name == component)
    path.parent.mkdir(parents=True, exist_ok=True)
    directory = path in (root, package, folder)
    if obstacle == "wrong type":
        path.touch() if directory else path.mkdir()
    else:
        outside = tmp_path / "outside" / component
        outside.parent.mkdir()
        path.symlink_to(outside)
        if obstacle == "link":
            outside.mkdir() if directory else outside.touch()
    before = tree(tmp_path)
    if path in (root, package):
        result = run(PACKAGE, root, "PKG-01", "Name")
        assert result.returncode == 2 and component in result.stderr
        assert tree(tmp_path) == before
    result = run(DELIVERABLE, package, "DEL-01-02", "Name")
    assert result.returncode == 2 and component in result.stderr
    assert tree(tmp_path) == before
    for stage in (["--prepared"], []):
        assert run(CHECK, *stage, folder).returncode == 1
        assert tree(tmp_path) == before


@pytest.mark.parametrize("identity", ["PKG-1", "PKG-1234", "PKG-０１", "PKG-01_extra",
                                      "DEL-01-1", "DEL-01-0001", "DEL-01-０１", "DEL-01-02_../other"])
def test_current_numeric_forms_match_scope_and_id_readers(tmp_path, identity):
    package = tmp_path / "PKG-01"
    package.mkdir()
    before = tree(tmp_path)
    tool, parent = (PACKAGE, tmp_path) if identity.startswith("PKG") else (DELIVERABLE, package)
    result = run(tool, parent, identity, "Name")
    assert result.returncode == 2 and "identity" in result.stderr
    assert tree(tmp_path) == before


@pytest.mark.parametrize("scope_text", [
    "", "---\npackage_id: PKG-01\n---\n",
    "---\nschema: chirality-deliverable-sow/v1\npackage_id: PKG-02\ndeliverable_id: DEL-01-02\n---\n",
    "---\nschema: chirality-deliverable-sow/v1\npackage_id: PKG-01\ndeliverable_id: DEL-01-03\n---\n",
])
def test_conflicting_scope_prevents_even_initial_declaration(tmp_path, scope_text):
    folder = tmp_path / "PKG-01" / "DEL-01-02"
    folder.mkdir(parents=True)
    (folder / "ScopeOfWork.md").write_text(scope_text)
    before = tree(tmp_path)
    result = run(DELIVERABLE, folder.parent, folder.name, "Name")
    assert result.returncode == 2 and "ScopeOfWork.md" in result.stderr
    assert tree(tmp_path) == before
    assert run(CHECK, "--prepared", folder).returncode == 1
    assert tree(tmp_path) == before


@pytest.mark.parametrize("dependency", ["Python 3", "PyYAML"])
def test_missing_prerequisite_prevents_current_operations(tmp_path, dependency):
    root = tmp_path / "execution"
    root.mkdir()
    interpreter = tmp_path / "python"
    if dependency == "PyYAML":
        # Suppress installed packages in the selected interpreter.
        interpreter.write_text('#!/bin/sh\nexec "$TEST_PYTHON" -S "$@"\n')
        interpreter.chmod(0o755)
    env = dict(os.environ, PYTHON=str(interpreter), TEST_PYTHON=sys.executable, PYTHONPATH="")
    before = tree(tmp_path)
    for tool, arguments, code in [
        (PACKAGE, [root, "PKG-01", "Name"], 2),
        (DELIVERABLE, [root / "PKG-01", "DEL-01-02", "Name"], 2),
        (CHECK, ["--prepared", root / "PKG-01" / "DEL-01-02"], 1),
    ]:
        result = subprocess.run(["zsh", tool, "--current", *arguments], env=env, text=True, capture_output=True)
        assert result.returncode == code and f"{dependency} unavailable" in result.stderr, result
        assert tree(tmp_path) == before
