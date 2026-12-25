"""Library v5 discovery, package integrity and selection boundaries."""
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

import jsonschema
import pytest

from tools.skill_runtime.resolve_skill import resolve
from tools.validation import validate_agent_instructions
from tools.validation.build_skill_index import (
    CENTRAL, CORE, CORE_DISPLAY_NAMES, encoded, parse_navigation, validate_and_build,
)
from tools.validation.method_eligibility import KNOWN_ROLES, parse_yaml_mapping
from tools.validation.skill_package import (
    CATALOG_SCHEMA, INDEX_SCHEMA, LIBRARY, NAME_RE, catalog_identity, inspect_skill,
    package_digest, read_skill,
)
from tools.validation.validate_skill_metadata import validate_skill_dir


ROOT = Path(__file__).resolve().parents[2]
TOOLS = ROOT / "tools/validation"
FIXTURE = json.loads((TOOLS / "fixtures/method_discovery_v1.json").read_text())
SCHEMA = json.loads((ROOT / "skills/catalog.schema.json").read_text())
POLICY = {"bindings": {"scope_path": "execution/PKG-03/DEL-03-03"}}


def local_root(root, source="project", name="example"):
    shutil.copytree(ROOT / "agents", root / "agents")
    package = root / "skills" / name
    package.mkdir(parents=True)
    (root / "skills/catalog.yaml").write_bytes(encoded({
        "schema": CATALOG_SCHEMA,
        "library": {"source": source, "sourceRootId": f"fixture-{source}"},
    }))
    (package / "SKILL.md").write_text(
        f"---\nname: {name}\ndescription: Test {name}\n---\n\n# {source}\n"
    )
    (package / "execution.json").write_bytes(encoded({
        "schema_version": 1, "compatible_roles": ["WORKING_ITEMS", "TASK"],
    }))
    (package / "support.md").write_text(f"Read this in {source}.")
    return root


def bundle(root):
    for folder in ("skills", "agents", "tools/scope_of_work"):
        shutil.copytree(ROOT / folder, root / folder, ignore=shutil.ignore_patterns("__pycache__"))
    return root


def cli(script, *args, root):
    return subprocess.run(
        [sys.executable, "-B", str(TOOLS / script), "--root", str(root), *args],
        cwd=root, capture_output=True, text=True,
    )


def verify_refusal(root, name):
    folder = root / "skills" / name
    assert not validate_skill_dir(folder, root)["valid"]
    with pytest.raises(ValueError):
        validate_and_build(root)
    index = root / "skills/index.json"
    for indexed in (True, False):
        if not indexed:
            index.unlink(missing_ok=True)
        with pytest.raises(ValueError):
            resolve(root, "WORKING_ITEMS", name, policy=POLICY)


V5_0_SKILLS = set("""
    create-skill prepare-sources-and-dbm data-app-spec domain-knowledge-intake
    analysis-binding data-app-build software-prd reverse-engineer-software
    project-decomp software-decomp define-work dependency-extract construct-local-work-graph
    project-setup scope-of-work scope-change audit-scope-closure bounded-reconciliation
    reconciliation reflect-on-work compare-library-derivations
""".split())
PRACTICE_SKILLS = {
    "engineer-the-environment", "develop-my-thinking", "develop-a-method",
    "develop-an-instrument", "discover-what-you-decided-for-me",
    "engineer-away-the-uncertainty", "question-the-comparison", "exercise-the-system",
}
ACTIVE = V5_0_SKILLS | PRACTICE_SKILLS | {
    "software-activation", "create-workflow", "conduct-independent-review",
    "visual-verification", "slop-audit", "local-model-delegation",
}
SUPERSEDED = {"develop-an-instrument-for-thinking", "develop-an-instrument-from-a-worked-example"}
PRESERVED = {"semantic-matrix-build", "lens-register", "semantic-lensing"}
RETIRED = set("""
    audit-decomp audit-dep-closure audit-epistemic audit-governance audit-hypergraph-closure
    content-digest dbm-concordance-seed dbm-concordance-verify dbm-draft-review
    dbm-postauthor-concordance dbm-publish dbm-publisher dbm-section-publish
    decomposition-package-review domain-decomp domain-documents domain-engine domain-hypergraph
    domain-prose-validate domain-source-atomize drawing-extract drawing-extract-page
    drawing-titleblock-page equation-audit equation-bbox-detect equation-flag-interpret
    equipment-costing-extract equipment-extract estimate-prep estimate-snapshot
    evaluation-protocol evaluation-report integrated-engineering-estimate-schedule
    kty-content-remediate kty-metadata-align pdf2md pdf2md-folio-extract pdf2md-orchestration
    pdf2md-page pdf2md-page-assets pdf2md-page-full project-setup-retained
    research-orchestration review scope-change-packet software-repository-reconnaissance
""".split())
RETIRED_SKILLS = {"deliverable-consistency", "drawing-titleblock-page", "preparation", "proposal-format", "researcher"}

# Group order follows catalog.yaml navigation.specialist authoring order.
SPECIALIST_GROUPS = [
    ("plan-organize", "Plan & organize"),
    ("research-understand", "Research & understand"),
    ("extract-documents", "Extract from documents"),
    ("build-maintain-software", "Build & maintain software"),
    ("review-check", "Review & check"),
]


def test_library_index_is_the_complete_skill_selection():
    catalog = json.loads((ROOT / "skills/catalog.yaml").read_text())
    jsonschema.Draft202012Validator.check_schema(SCHEMA)
    jsonschema.validate(catalog, SCHEMA)
    index = validate_and_build(ROOT)
    assert (ROOT / "skills/index.json").read_bytes() == encoded(index)
    assert index["schema"] == INDEX_SCHEMA
    assert index["library"] == LIBRARY
    assert index["centralSkillNames"] == list(CENTRAL)
    assert [e["name"] for e in index["methods"]] == sorted(ACTIVE)
    assert len(V5_0_SKILLS) == 21 and len(ACTIVE) == 35 and len(RETIRED) == 46
    assert not (ACTIVE & (PRESERVED | RETIRED | RETIRED_SKILLS | SUPERSEDED))
    assert {p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md")} == ACTIVE
    assert {m["name"] for m in index["methods"] if m["central"]} == set(CENTRAL)
    assert not list((ROOT / "skills").rglob("WORKFLOW.md"))
    assert not list((ROOT / "workflows").glob("*/WORKFLOW.md"))
    assert not (ROOT / "workflows/index.json").exists()
    assert not (ROOT / "tools/workflow_runtime/resolve_workflow.py").exists()
    assert not (TOOLS / "validate_workflow_metadata.py").exists()
    assert not (TOOLS / "build_workflow_index.py").exists()
    pins = json.loads((ROOT / "skills/integrity.json").read_text())["packages"]
    assert set(pins) == ACTIVE
    for item in index["methods"]:
        name = item["name"]
        assert item["kind"] == "skill" and item["path"] == f"skills/{name}/SKILL.md"
        assert item["source"] == "bundled" and item["sourceRootId"] == "chirality-library"
        assert item["metadata"]["kind"] == "instruction" and item["metadata"]["surface"] == "skill"
        assert all(isinstance(v, str) for v in item["metadata"].values())
        assert {"SKILL.md", "execution.json"} <= set(item["resources"])
        folder = ROOT / "skills" / name
        assert item["execution"] == json.loads((folder / "execution.json").read_text())
        assert item["executionRoleIds"] == item["execution"]["compatible_roles"]
        assert "INTERLOCUTOR" not in item["executionRoleIds"]
        assert item["packageSha256"] == pins[name]
        assert item["description"] == read_skill(ROOT, name)["metadata"]["description"]
    assert index["discoveryContract"]["malformedHigherPrecedence"] == "block-identity"
    assert index["discoveryContract"]["collisionHandling"] == "expose-all-qualified-candidates"


def test_bundled_navigation_covers_the_population_once():
    catalog = json.loads((ROOT / "skills/catalog.yaml").read_text())
    placement = parse_navigation(catalog["navigation"])
    methods = {e["name"]: e for e in validate_and_build(ROOT)["methods"]}
    assert {k: e["navigation"] for k, e in methods.items()} == placement
    assert list(placement)[:len(CORE)] == list(CORE)
    for i, name in enumerate(CORE):
        p = placement[name]
        assert (p["category"], p["tier"], p["order"]) == ("core", "primary", i)
        assert p.get("displayName") == CORE_DISPLAY_NAMES.get(name)
    assert "software-prd" in CORE and "software-prd" not in CENTRAL
    assert set(CENTRAL) <= set(CORE)
    groups = catalog["navigation"]["specialist"]
    assert [(g["key"], g["label"]) for g in groups] == SPECIALIST_GROUPS
    for i, group in enumerate(groups):
        for pos, entry in enumerate(group["skills"]):
            assert placement[entry["name"]] == {
                "category": "specialist", "order": pos, "tier": entry.get("tier", "primary"),
                "group": {"key": group["key"], "label": group["label"], "order": i},
            }
    assert placement["analysis-binding"]["tier"] == "supporting"
    assert placement["scope-of-work"]["tier"] == "primary"


def test_skill_guide_reaches_every_bundled_method():
    """LIB-14. A reader using the guide can reach each skill without a catalog client."""
    import re

    guide = (ROOT / "skills/README.md").read_text()
    linked = set(re.findall(r"\]\(([a-z0-9-]+)/SKILL\.md\)", guide))
    assert linked == ACTIVE


def test_independent_review_can_be_supplied_alone_and_missing_method_is_refused(tmp_path):
    """LIB-15. Only the selected reviewer entry travels. A missing entry cannot be substituted."""
    name = "conduct-independent-review"
    root = bundle(tmp_path)
    entry = root / "skills" / name / "SKILL.md"
    for role in ("HELP_HUMAN", "HELPS_HUMANS", "WORKING_ITEMS", "TASK"):
        result = resolve(root, role, name)
        assert [c["path"] for c in result["context"]] == [
            f"agents/AGENT_{role}.md", f"skills/{name}/SKILL.md",
        ]
        assert result["context"][1]["content"] == entry.read_text()
        assert not result["resolved_commands"]
    with pytest.raises(ValueError, match="incompatible"):
        resolve(root, "INTERLOCUTOR", name)
    entry.unlink()
    verify_refusal(root, name)


def test_activation_works_directly_and_keeps_the_setup_route():
    """DEL-06-03 AC-004 and AC-007. Each route keeps its own sources and the same limits."""
    resource = "resources/project-controls.md"
    direct = resolve(ROOT, "WORKING_ITEMS", "software-activation", [resource])
    setup = resolve(ROOT, "WORKING_ITEMS", "project-setup", ["resources/software-activation.md"])
    assert direct["execution"] == setup["execution"]
    assert direct["execution"]["compatible_roles"] == ["WORKING_ITEMS"]
    assert [item["path"] for item in direct["context"][1:]] == [
        "skills/software-activation/SKILL.md", f"skills/software-activation/{resource}",
    ]
    assert "../../software-activation/SKILL.md" in setup["context"][-1]["content"]
    assert not direct["resolved_commands"] and not setup["resolved_commands"]


def test_matrix_and_comparison_are_separately_requested_resources():
    """LIB-14 and LIB-15. Each optional aid is addressable and stays outside the default brief."""
    for name, resource in (
        ("create-skill", "resources/framework-matrix.md"),
        ("engineer-the-environment", "resources/compare-conditions.md"),
    ):
        entry = resolve(ROOT, "HELP_HUMAN", name)
        full = resolve(ROOT, "HELP_HUMAN", name, [resource])
        assert [item["path"] for item in entry["context"][1:]] == [f"skills/{name}/SKILL.md"]
        assert resource in entry["context"][1]["content"]
        assert full["context"][:-1] == entry["context"]
        assert full["context"][-1]["content"] == (ROOT / "skills" / name / resource).read_text()
    for name in PRACTICE_SKILLS:
        result = resolve(ROOT, "TASK", name)
        assert set(result["execution"]["compatible_roles"]) == {
            "HELP_HUMAN", "HELPS_HUMANS", "WORKING_ITEMS", "TASK",
        }
        assert not result["resolved_commands"]


@pytest.mark.parametrize("alter", [
    lambda n: n["core"].reverse(),
    lambda n: n["core"].pop(),
    lambda n: n["core"][0].update(displayName="wrong"),
    lambda n: n["specialist"][0]["skills"].append({"name": "project-setup"}),
    lambda n: n["specialist"][0].update(key="bad--name"),
    lambda n: n["specialist"][0].update(label="  "),
    lambda n: n["specialist"][0].update(skills=[]),
    lambda n: n["specialist"][1].update(key=n["specialist"][0]["key"]),
    lambda n: n["specialist"][0]["skills"][0].update(tier="optional"),
    lambda n: n.update(superseded=[]),
])
def test_invalid_navigation_rejected(alter):
    nav = json.loads((ROOT / "skills/catalog.yaml").read_text())["navigation"]
    alter(nav)
    with pytest.raises(ValueError):
        parse_navigation(nav)


@pytest.mark.parametrize("change", ["duplicate", "missing", "ghost", "central", "missing-entry", "extra"])
def test_inventory_mismatch_rejected(tmp_path, change):
    root = bundle(tmp_path)
    path = root / "skills/catalog.yaml"
    c = json.loads(path.read_text())
    group = c["navigation"]["specialist"][0]["skills"]
    if change == "duplicate":
        group[0] = group[1]
    elif change == "missing":
        group.pop()
    elif change == "ghost":
        group[0]["name"] = "ghost"
    elif change == "central":
        c["centralSkillNames"].reverse()
    elif change == "extra":
        (root / "skills/extra").mkdir()
    else:
        (root / "skills/project-setup/SKILL.md").unlink()
    path.write_bytes(encoded(c))
    with pytest.raises(ValueError):
        validate_and_build(root)


def test_registration_does_not_follow_a_flat_document_or_private_draft(tmp_path):
    root = local_root(tmp_path)
    (root / "skills/SKILL.md").write_text("Only a document.")
    (root / "drafts").mkdir()
    (root / "drafts/SKILL.md").write_text("A private draft.")
    (root / "workflows/example").mkdir(parents=True)
    (root / "workflows/example/WORKFLOW.md").write_text("Not selected.")
    jsonschema.validate(json.loads((root / "skills/catalog.yaml").read_text()), SCHEMA)
    built = validate_and_build(root)
    assert [row["name"] for row in built["methods"]] == ["example"]
    assert built["methods"][0]["source"] == "project"
    assert not (root / "skills/index.json").exists()
    label = "fixture-project:project:skill:example"
    result = resolve(root, "TASK", label, ["support.md"])
    assert result["context"][-1]["content"] == "Read this in project."
    with pytest.raises(ValueError):
        resolve(root, "TASK", "drafts")
    with pytest.raises(ValueError):
        resolve(root, "TASK", "fixture-project:project:workflow:example")


@pytest.mark.parametrize("origin,root_id", [
    ("project", "chirality-library"), ("bundled", "local"), ("unknown", "anything"),
    ("project", "invalid root id"), ("user", ""), ("project", 123),
])
def test_an_invalid_or_misrepresented_origin_is_refused(tmp_path, origin, root_id):
    root = local_root(tmp_path)
    path = root / "skills/catalog.yaml"
    doc = json.loads(path.read_text())
    doc["library"].update(source=origin, sourceRootId=root_id)
    path.write_bytes(encoded(doc))
    verify_refusal(root, "example")


@pytest.mark.parametrize("invalid", [
    "allowed-tools: Read",
    "allowed-tools: Bash(python3 tools/validation/build_skill_index.py:*)",
    "metadata:\n  upstream: {source: x, edition: library-v5.0.0}",
    "metadata:\n  owner: [one, two]",
    "metadata:\n  numbered: 5",
    "metadata:\n  4: text",
    "metadata:\n  owner: x\n  owner: y",
    "metadata:\n  surface: workflow",
    "name: again", "description: again", "extra: value",
    "compatibility: " + "a" * 501,
])
def test_header_cannot_widen_authority_or_misstate_ancestry(tmp_path, invalid):
    root = local_root(tmp_path)
    check = root / "skills/example"
    (root / "tools").mkdir()
    (root / "tools/example.py").write_text("raise RuntimeError()")
    policy = {"schema_version": 1, "compatible_roles": ["WORKING_ITEMS"],
              "tools": {"commands": ["python3 tools/example.py:work/**"]}}
    (check / "execution.json").write_bytes(encoded(policy))
    assert validate_and_build(root)["methods"][0]["execution"] == policy
    assert resolve(root, "WORKING_ITEMS", "example")["execution"] == policy
    p = check / "SKILL.md"
    p.write_text(p.read_text().replace("description:", invalid.replace(
        "tools/validation/build_skill_index.py:*", "tools/example.py:work/**"
    ) + "\ndescription:"))
    verify_refusal(root, "example")
    assert json.loads((check / "execution.json").read_bytes()) == policy


@pytest.mark.parametrize("value", [
    "", "---\nname: example\ndescription: x\n---\n", "---\nname: example\ndescription: x\n---suffix\nText",
    "---\nname: other\ndescription: x\n---\nText", "---\nname: example\ndescription:\n---\nText",
    "---\nname: example\ndescription: " + "a" * 1025 + "\n---\ntext",
    "---\nname: example\ndescription: a\nmetadata: [one]\n---\ntext",
])
def test_complete_entry_required(tmp_path, value):
    root = local_root(tmp_path)
    (root / "skills/example/SKILL.md").write_text(value)
    verify_refusal(root, "example")


def test_discovery_fixtures_and_registry_are_consistent():
    from tools.skill_runtime.resolve_skill import KNOWN_ROLES as resolved_roles
    registry = json.loads((ROOT / "agents/registry.json").read_text())
    assert registry["skill_catalog"] == {"schema": INDEX_SCHEMA, "catalog": "skills/catalog.yaml", "index": "skills/index.json"}
    roles = registry["roles"]
    assert tuple(roles) == KNOWN_ROLES == resolved_roles
    assert tuple(role for role, _ in validate_agent_instructions.CANONICAL_ROLES) == KNOWN_ROLES
    assert tuple(row["id"] for row in FIXTURE["roleDescriptors"]) == KNOWN_ROLES
    for item in FIXTURE["roleDescriptors"]:
        config = roles[item["id"]]
        assert (item["agentType"], item["directEntry"], item["defaultForNewChat"], item["instruction"]) == (
            config["type"], config["direct_entry"], config["default_for_new_chat"], config["instruction"])
    for case in FIXTURE["methodNameCases"]:
        assert bool(NAME_RE.fullmatch(case["name"])) is case["valid"]
    for case in FIXTURE["packageYamlCases"]:
        if "expectedError" in case:
            with pytest.raises(ValueError, match="duplicate key"):
                parse_yaml_mapping(case["yaml"], case["id"])
        else:
            assert parse_yaml_mapping(case["yaml"], case["id"]) == case["expected"]


@pytest.mark.parametrize("case", FIXTURE["skillExecutionCases"], ids=lambda c: c["id"])
def test_execution_conditions_are_identical_in_all_readers(tmp_path, case):
    root = local_root(tmp_path)
    filename = root / "skills/example/execution.json"
    if case["executionJson"] is None:
        filename.unlink()
    else:
        filename.write_bytes(encoded(case["executionJson"]))
    if "expectedError" in case:
        verify_refusal(root, "example")
        return
    item = validate_and_build(root)["methods"][0]
    assert item["executionRoleIds"] == case["expectedExecutionRoleIds"]
    assert item["execution"] == case["executionJson"]
    for role in KNOWN_ROLES:
        if role in case["expectedExecutionRoleIds"]:
            assert resolve(root, role, "example")["execution"] == item["execution"]
        else:
            with pytest.raises(ValueError, match="incompatible"):
                resolve(root, role, "example")


@pytest.mark.parametrize("bad", [
    '{"schema_version":true,"compatible_roles":["TASK"]}',
    '{"schema_version":1,"compatible_roles":["TASK"],"compatible_roles":[]}',
    '{"schema_version":1,"compatible_roles":["TASK","TASK"]}',
    '{"schema_version":1,"compatible_roles":["UNKNOWN"]}',
    '{"schema_version":1,"compatible_roles":["TASK"],"tools":{"commands":["invalid"]}}',
    '{"schema_version":1,"compatible_roles":["TASK"],"tools":{"commands":["python3 tools/absent.py:*"]}}',
    '{"schema_version":1,"compatible_roles":["TASK"],"tools":{"capabilities":["read","read"]}}',
])
def test_invalid_execution_is_never_treated_as_an_omission(tmp_path, bad):
    root = local_root(tmp_path)
    (root / "skills/example/execution.json").write_text(bad)
    verify_refusal(root, "example")


@pytest.mark.parametrize("link", ["package", "collection", "file", "directory", "hardlink", "broken"])
def test_escaping_and_linked_resources_are_refused(tmp_path, link):
    root = local_root(tmp_path / "local")
    package = root / "skills/example"
    outside = tmp_path / "outside"
    if link in {"collection", "package"}:
        target = package if link == "package" else package.parent
        target.rename(outside)
        target.symlink_to(outside, target_is_directory=True)
    elif link == "directory":
        outside.mkdir()
        (package / "other").symlink_to(outside, target_is_directory=True)
    elif link == "hardlink":
        (package / "linked.md").hardlink_to(package / "support.md")
    else:
        if link == "file":
            outside.write_text("Not a resource.")
        (package / "linked.md").symlink_to(outside)
    verify_refusal(root, "example")


def test_earlier_discovery_surfaces_cannot_register_a_skill(tmp_path):
    root = local_root(tmp_path)
    (root / "skills/example/WORKFLOW.md").write_text("Different instructions.")
    verify_refusal(root, "example")
    for name in ("--legacy-task-contract", "skills"):
        assert cli("validate_skill_metadata.py", name, root=root).returncode == 2
    raw = (root / "skills/catalog.yaml").read_text()
    (root / "skills/catalog.yaml").write_text(raw.replace(CATALOG_SCHEMA, "chirality-workflow-catalog/v1"))
    with pytest.raises(ValueError, match="unsupported"):
        catalog_identity(root)


def test_altering_a_resource_changes_local_index_without_touching_entry(tmp_path):
    root = local_root(tmp_path)
    p = root / "skills/example/support.md"
    index = root / "skills/index.json"
    for original in (None, b"{}\n"):
        if original is not None:
            index.write_bytes(original)
        assert cli("build_skill_index.py", "--check", root=root).returncode == 1
        assert (index.read_bytes() if index.exists() else None) == original
    assert cli("build_skill_index.py", root=root).returncode == 0
    assert cli("validate_skill_metadata.py", "--json", root=root).returncode == 0
    original = index.read_bytes()
    p.write_text("Updated material")
    assert cli("build_skill_index.py", "--check", root=root).returncode == 1
    assert cli("validate_skill_metadata.py", "--json", root=root).returncode == 1
    assert original == index.read_bytes()
    assert validate_and_build(root)["methods"][0]["packageSha256"] != json.loads(original)["methods"][0]["packageSha256"]
    assert cli("build_skill_index.py", "--refresh-integrity", root=root).returncode == 1
    assert not (root / "skills/integrity.json").exists()


@pytest.mark.parametrize("damage", [
    "entry", "origin", "resource", "missing-resource", "extra", "mode",
    "missing-companion", "former-default", "wider-role", "preapproval", "nested-provenance",
    "changed-command", "unavailable-tool", "forged-reference",
])
def test_bundled_selection_requires_independent_package_integrity(tmp_path, damage):
    root = bundle(tmp_path)
    name = "project-setup"
    if damage == "former-default":
        name = "bounded-reconciliation"
    if damage in {"changed-command", "unavailable-tool"}:
        name = "scope-of-work"
    pkg = root / "skills" / name
    p = pkg / "SKILL.md"
    companion = pkg / "execution.json"
    resource = pkg / "resources/current-project.md"
    ref = root / "skills/integrity.json"
    original_ref = ref.read_bytes()
    original_index = (root / "skills/index.json").read_bytes()
    assert validate_skill_dir(pkg, root)["valid"]
    assert resolve(root, "WORKING_ITEMS", name, policy=POLICY)["skill"] == name
    if damage == "entry":
        p.write_bytes(p.read_bytes() + b"\nErroneous advice.\n")
    elif damage == "origin":
        p.write_text(p.read_text().replace("metadata:\n", "metadata:\n  chirality-origin: imaginary\n", 1))
    elif damage in ("resource", "forged-reference"):
        resource.write_text("Changed advice.")
        if damage == "forged-reference":
            forged = json.loads(original_ref)
            forged["packages"][name] = package_digest(inspect_skill(root, name, bundled=True))
            ref.write_bytes(encoded(forged))
    elif damage == "missing-resource":
        resource.unlink()
    elif damage == "extra":
        (pkg / "extra.md").write_text("Unexamined material")
    elif damage == "mode":
        p.chmod(0o755)
    elif damage in ("missing-companion", "former-default"):
        companion.unlink()
    elif damage == "wider-role":
        cfg = json.loads(companion.read_text())
        cfg["compatible_roles"].append("TASK")
        companion.write_bytes(encoded(cfg))
    elif damage == "preapproval":
        p.write_text(p.read_text().replace("metadata:", "allowed-tools: Read\nmetadata:"))
    elif damage == "nested-provenance":
        p.write_text(p.read_text().replace("metadata:\n", "metadata:\n  upstream: {source: test}\n"))
    elif damage == "changed-command":
        companion.write_text(companion.read_text().replace("{scope_path}/**", "*", 1))
    elif damage == "unavailable-tool":
        (root / "tools/scope_of_work/validate_scope_of_work.py").unlink()
    before = ref.read_bytes()
    assert cli("build_skill_index.py", root=root).returncode == 1
    assert original_index == (root / "skills/index.json").read_bytes()
    assert ref.read_bytes() == before
    verify_refusal(root, name)


def test_current_and_excluded_skills_with_and_without_an_index(tmp_path):
    """IF-12. Both forms select the current instruction package without aliases or fallback."""
    root = bundle(tmp_path)
    for present in (True, False):
        if not present:
            (root / "skills/index.json").unlink()
        for name in sorted(RETIRED | PRESERVED | RETIRED_SKILLS | SUPERSEDED | {"t3-workflows", "change"}):
            for choice in (name, "chirality-library:bundled:skill:" + name):
                with pytest.raises(ValueError, match="unknown skill"):
                    resolve(root, "WORKING_ITEMS", choice)
        for name in (
            "create-skill", "create-workflow", "develop-my-thinking",
            "develop-a-method", "develop-an-instrument", "conduct-independent-review",
        ):
            for choice in (name, "chirality-library:bundled:skill:" + name):
                result = resolve(root, "WORKING_ITEMS", choice)
                assert [entry["path"] for entry in result["context"]] == [
                    "agents/AGENT_WORKING_ITEMS.md", f"skills/{name}/SKILL.md",
                ]
                assert result["resolved_commands"] == []
        for m in validate_and_build(root)["methods"]:
            role = m["executionRoleIds"][0]
            chosen = resolve(root, role, m["name"], m["resources"], POLICY)
            assert chosen["methods"][0]["kind"] == "skill"
            observed = {x["path"]: x["sha256"] for x in chosen["context"]}
            for rel in m["resources"]:
                p = Path("skills") / m["name"] / rel
                assert observed[p.as_posix()] == hashlib.sha256((root / p).read_bytes()).hexdigest()


@pytest.mark.parametrize("name", ["project-setup", "conduct-independent-review"])
def test_combining_reader_exposes_qualified_collisions_and_blocks_malformed_winner(tmp_path, name):
    """IF-13. This fixture combines three catalogs. The actual resolver reads one root."""
    project = local_root(tmp_path / "project", "project", name)
    user = local_root(tmp_path / "user", "user", name)
    roots = [ROOT, user, project]
    indexes = {r: validate_and_build(r) for r in roots}
    order = indexes[ROOT]["precedence"]
    assert order == ["project", "user", "bundled"]

    def combine(available, qualified=None):
        hits = []
        for r in available:
            item, = [m for m in indexes[r]["methods"] if m["name"] == name]
            hits.append(({k: item[k] for k in ("source", "sourceRootId", "kind", "name")}, r))
        hits.sort(key=lambda h: order.index(h[0]["source"]))
        selected, r = next(h for h in hits if qualified is None or qualified == h[0])
        return [ref for ref, _ in hits], resolve(r, "WORKING_ITEMS", methods=[selected])

    expected = [
        {"source": s, "sourceRootId": k, "kind": "skill", "name": name}
        for s, k in [("project", "fixture-project"), ("user", "fixture-user"), ("bundled", "chirality-library")]
    ]
    for i, root in enumerate(reversed(roots)):
        shown, winner = combine(roots[:3-i])
        assert shown == expected[i:] and winner["methods"] == [expected[i]]
        shown, chosen = combine(roots, expected[i])
        assert shown == expected and chosen["methods"] == [expected[i]]
        assert chosen["context"][1]["content"] == (root / "skills" / name / "SKILL.md").read_text()
    support = project / "skills" / name / "support.md"
    before = combine(roots)[1]["method_executions"][0]["package_sha256"]
    support.write_text("Deliberate local variation")
    _, updated = combine(roots)
    assert updated["method_executions"][0]["package_sha256"] != before
    assert resolve(project, "TASK", name, ["support.md"])["context"][-1]["content"] == support.read_text()
    (project / "skills" / name / "execution.json").unlink()
    with pytest.raises(ValueError, match="execution.json"):
        combine(roots)
    shown, chosen = combine(roots, expected[-1])
    assert shown == expected and chosen["methods"] == [expected[-1]]
    assert chosen["execution"]["compatible_roles"] == (
        ["WORKING_ITEMS"] if name == "project-setup"
        else ["HELP_HUMAN", "HELPS_HUMANS", "WORKING_ITEMS", "TASK"]
    )


def test_local_package_inventory_accounts_for_generated_files(tmp_path):
    root = local_root(tmp_path)
    expected = validate_and_build(root)
    cache = root / "skills/example/__pycache__"
    cache.mkdir()
    (cache / "example.cpython-313.pyc").write_bytes(b"disposable")
    assert validate_and_build(root) != expected
    (cache / "example.cpython-313.pyc").unlink()
    (cache / "unexpected.txt").write_text("A real file")
    assert validate_and_build(root) != expected


def test_bundled_bytecode_is_refused_without_refreshing_trust(tmp_path):
    """DEL-03-03 AC-001. Even genuine cache files are outside the checked source set."""
    root = bundle(tmp_path)
    folder = root / "skills/data-app-spec/tools"
    subprocess.run([sys.executable, "-I", "-m", "py_compile", folder / "check_spec.py"], check=True)
    assert list((folder / "__pycache__").glob("check_spec.*.pyc"))
    verify_refusal(root, "data-app-spec")


def test_known_workflow_roots_refuse_overlap_before_writing(tmp_path):
    """DEL-03-03 VER-002. A watched directory and skill output must be disjoint."""
    root = local_root(tmp_path / "local")
    index = root / "skills/index.json"
    watched = tmp_path / "watched"
    watched.mkdir()
    alias = watched / "link"
    alias.symlink_to(root / "skills/example", target_is_directory=True)
    for path in (root, root / "skills", root / "skills/example", alias):
        result = cli("build_skill_index.py", "--loader-root", watched, "--loader-root", path, root=root)
        assert result.returncode == 1 and "overlap" in result.stderr
        assert not index.exists()
    alias.unlink()
    index.symlink_to(watched / "generated.json")
    result = cli("build_skill_index.py", "--loader-root", watched, root=root)
    assert result.returncode == 1 and not list(watched.iterdir())
    index.unlink()
    assert cli("build_skill_index.py", "--loader-root", watched, root=root).returncode == 0
    assert index.is_file() and not list(watched.iterdir())


def test_skill_documents_reach_their_shared_library_references():
    """LIB-15. The package digest alone does not cover links to sibling skills and tools."""
    import re

    count = 0
    for name in ACTIVE:
        for doc in (ROOT / "skills" / name).rglob("*.md"):
            for ref in re.findall(r"\]\((\.\.?/[^#)\s]+)", doc.read_text()):
                target = (doc.parent / ref).resolve()
                assert target.is_relative_to(ROOT) and target.exists(), (doc, ref)
                count += 1
    assert count > 0
