import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from build_workflow_index import CENTRAL, CORE, CORE_DISPLAY_NAMES, parse_navigation, parse_yaml_mapping, validate_and_build
from validate_skill_metadata import validate_skill_dir
from validate_workflow_metadata import validate_workflow_dir
from tools.workflow_runtime.resolve_workflow import command_allowed, resolve


ROOT = Path(__file__).resolve().parents[2]


def _core_navigation() -> list:
    return [
        {"name": name, **({"displayName": CORE_DISPLAY_NAMES[name]} if name in CORE_DISPLAY_NAMES else {})}
        for name in CORE
    ]


def _write_catalog(root: Path, specialist=None, superseded=None, source="bundled") -> None:
    (root / "workflows" / "catalog.yaml").write_text(json.dumps({
        "schema": "chirality-workflow-catalog/v1",
        "library": {"source": source, "sourceRootId": f"fixture-{source}"},
        "centralWorkflowNames": list(CENTRAL),
        "navigation": {"core": _core_navigation(), "specialist": specialist or [], "superseded": superseded or []},
    }))


def _write_package(workflows: Path, name: str) -> None:
    package = workflows / name
    package.mkdir()
    (package / "WORKFLOW.md").write_text(f"---\nname: {name}\ndescription: Fixture {name}\n---\n\n# {name}\n")


def _fixture_root(tmp_path: Path, source="bundled") -> Path:
    workflows = tmp_path / "workflows"
    workflows.mkdir(parents=True)
    _write_catalog(tmp_path, source=source)
    shutil.copytree(ROOT / "agents", tmp_path / "agents")
    for name in CORE:
        _write_package(workflows, name)
        (workflows / name / "execution.json").write_text(json.dumps({"schema_version": 1, "compatible_roles": ["WORKING_ITEMS"]}))
    return tmp_path


# LIB-07 and LIB-08 partition of the reviewed 031716443c catalog.
ACTIVE = set("""
    create-workflow prepare-sources-and-dbm data-app-spec domain-knowledge-intake
    analysis-binding data-app-build software-prd reverse-engineer-software
    project-decomp software-decomp define-work dependency-extract construct-local-work-graph
    project-setup scope-of-work scope-change audit-scope-closure bounded-reconciliation
    reconciliation reflect-on-work compare-library-derivations
""".split())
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


def _catalog_specialist_members() -> dict:
    """Authored specialist membership, in order, keyed by group (catalog.yaml is strict JSON)."""
    catalog = json.loads((ROOT / "workflows/catalog.yaml").read_text(encoding="utf-8"))
    return {
        group["key"]: [item["name"] for item in group["workflows"]]
        for group in catalog["navigation"]["specialist"]
    }


def test_root_index_is_fresh_and_classification_is_bounded():
    index = validate_and_build(ROOT)
    assert (ROOT / "workflows/index.json").read_text() == json.dumps(index, indent=2, sort_keys=False) + "\n"
    workflows = [item for item in index["methods"] if item["kind"] == "workflow"]
    skills = [item for item in index["methods"] if item["kind"] == "skill"]
    assert {item["name"] for item in workflows if item["central"]} == set(CENTRAL)
    assert len(ACTIVE | PRESERVED | RETIRED) == 70
    assert len(ACTIVE) == 21 and len(RETIRED) == 46
    assert {item["name"] for item in workflows} == ACTIVE
    assert all(item["compatibility"] == "canonical" for item in workflows)
    assert skills == []
    # The legacy alias ledgers were retired; the index carries no alias section.
    assert "legacy" not in index
    # Current dependency authoring has one native path, with no central-DAG
    # package silently restoring the former method.
    assert not {"project-dag", "scc-resolution-case"} & {item["name"] for item in workflows}


def test_root_navigation_partition_is_complete_and_ordered():
    index = validate_and_build(ROOT)
    workflows = {item["name"]: item for item in index["methods"] if item["kind"] == "workflow"}
    assert set(workflows) == {folder.name for folder in (ROOT / "workflows").iterdir() if (folder / "WORKFLOW.md").is_file()}
    assert all("navigation" in item for item in workflows.values())
    core = sorted((item for item in workflows.values() if item["navigation"]["category"] == "core"), key=lambda item: item["navigation"]["order"])
    assert [item["name"] for item in core] == list(CORE)
    assert [item["navigation"]["order"] for item in core] == list(range(len(CORE)))
    assert {item["name"]: item["navigation"].get("displayName") for item in core if "displayName" in item["navigation"]} == CORE_DISPLAY_NAMES
    assert all(item["navigation"]["tier"] == "primary" and "group" not in item["navigation"] for item in core)
    assert workflows["software-prd"]["navigation"]["category"] == "core" and not workflows["software-prd"]["central"]
    assert workflows["software-prd"]["executionRoleIds"] == ["HELP_HUMAN", "HELPS_HUMANS", "WORKING_ITEMS"]
    assert set(CENTRAL) <= set(CORE)
    specialist = [item for item in workflows.values() if item["navigation"]["category"] == "specialist"]
    catalog_members = _catalog_specialist_members()
    assert len(specialist) == sum(len(names) for names in catalog_members.values())
    groups = {}
    members = {}
    group_identity = {}
    for item in specialist:
        navigation = item["navigation"]
        assert set(navigation) == {"category", "tier", "order", "group"}
        assert navigation["tier"] in ("primary", "supporting")
        assert set(navigation["group"]) == {"key", "label", "order"} and navigation["group"]["label"].strip()
        groups.setdefault(navigation["group"]["key"], []).append(navigation["order"])
        members.setdefault(navigation["group"]["key"], []).append((navigation["order"], item["name"]))
        group_identity.setdefault(navigation["group"]["key"], set()).add((navigation["group"]["label"], navigation["group"]["order"]))
    assert {key: [name for _, name in sorted(entries)] for key, entries in members.items()} == catalog_members
    assert all(sorted(orders) == list(range(len(orders))) for orders in groups.values())
    assert group_identity == {key: {(label, order)} for order, (key, label) in enumerate(SPECIALIST_GROUPS)}
    assert workflows["analysis-binding"]["navigation"]["tier"] == "supporting"
    assert workflows["scope-of-work"]["navigation"]["tier"] == "primary"
    retired = {"deliverable-consistency", "preparation", "proposal-format", "researcher", "software-code-review", "software-defect-diagnosis"}
    assert not retired & set(workflows)
    assert workflows["construct-local-work-graph"]["navigation"]["group"]["key"] == "plan-organize"
    assert workflows["bounded-reconciliation"]["navigation"]["group"]["key"] == "review-check"
    assert len(core) + len(specialist) == len(workflows)


def test_navigation_partition_rejects_missing_extra_and_malformed_entries(tmp_path):
    root = _fixture_root(tmp_path)
    workflows = root / "workflows"
    _write_package(workflows, "helper")
    with pytest.raises(ValueError, match=r"missing=\['helper'\], extra=\[\]"):
        validate_and_build(root)
    _write_catalog(root, specialist=[{"key": "tools", "label": "Tools", "workflows": [{"name": "helper"}, {"name": "ghost", "tier": "supporting"}]}])
    with pytest.raises(ValueError, match=r"missing=\[\], extra=\['ghost'\]"):
        validate_and_build(root)
    _write_catalog(root, specialist=[{"key": "tools", "label": "Tools", "workflows": [{"name": "helper", "tier": "optional"}]}])
    with pytest.raises(ValueError, match="tier"):
        validate_and_build(root)
    _write_catalog(root, specialist=[{"key": "tools", "label": " ", "workflows": [{"name": "helper"}]}])
    with pytest.raises(ValueError, match="non-empty label"):
        validate_and_build(root)
    _write_catalog(root, specialist=[
        {"key": "tools", "label": "Tools", "workflows": [{"name": "helper"}]},
        {"key": "tools", "label": "Again", "workflows": [{"name": "helper"}]},
    ])
    with pytest.raises(ValueError, match="more than once|not unique"):
        validate_and_build(root)
    _write_catalog(root, specialist=[{"key": "tools", "label": "Tools", "workflows": [{"name": "helper"}]}])
    descriptor = next(item for item in validate_and_build(root)["methods"] if item["name"] == "helper")
    assert descriptor["compatibility"] == "canonical"
    assert descriptor["navigation"] == {"category": "specialist", "tier": "primary", "order": 0, "group": {"key": "tools", "label": "Tools", "order": 0}}
    _write_package(workflows, "second")
    _write_catalog(root, specialist=[
        {"key": "tools", "label": "Tools", "workflows": [{"name": "helper"}]},
        {"key": "more", "label": "More", "workflows": [{"name": "second", "tier": "supporting"}]},
    ])
    by_name = {item["name"]: item for item in validate_and_build(root)["methods"]}
    assert by_name["second"]["navigation"] == {"category": "specialist", "tier": "supporting", "order": 0, "group": {"key": "more", "label": "More", "order": 1}}
    assert by_name["helper"]["navigation"]["group"]["order"] == 0


def test_navigation_superseded_requires_current_replacement(tmp_path):
    root = _fixture_root(tmp_path)
    workflows = root / "workflows"
    _write_package(workflows, "old-helper")
    _write_package(workflows, "helper")
    _write_catalog(root, specialist=[{"key": "tools", "label": "Tools", "workflows": [{"name": "helper"}]}],
                   superseded=[{"name": "old-helper", "replacedBy": "vanished"}])
    with pytest.raises(ValueError, match="replacedBy must name an existing non-superseded workflow"):
        validate_and_build(root)
    _write_catalog(root, specialist=[{"key": "tools", "label": "Tools", "workflows": [{"name": "helper"}]}],
                   superseded=[{"name": "old-helper", "replacedBy": "old-helper"}])
    with pytest.raises(ValueError, match="replacedBy must name an existing non-superseded workflow"):
        validate_and_build(root)
    _write_catalog(root, specialist=[{"key": "tools", "label": "Tools", "workflows": [{"name": "helper"}]}],
                   superseded=[{"name": "old-helper", "replacedBy": "helper"}])
    by_name = {item["name"]: item for item in validate_and_build(root)["methods"]}
    assert by_name["old-helper"]["compatibility"] == "legacy"
    assert by_name["old-helper"]["navigation"] == {"category": "superseded", "tier": "primary", "order": 0, "supersededBy": "helper"}
    assert by_name["helper"]["compatibility"] == "canonical"
    assert all(by_name[name]["compatibility"] == "canonical" for name in CORE)


def test_navigation_core_is_fixed_and_display_names_are_bounded():
    with pytest.raises(ValueError, match="core must be exactly"):
        parse_navigation({"core": _core_navigation()[:6], "specialist": [], "superseded": []})
    reordered = list(reversed(_core_navigation()))
    with pytest.raises(ValueError, match="core must be exactly"):
        parse_navigation({"core": reordered, "specialist": [], "superseded": []})
    renamed = [dict(item) for item in _core_navigation()]
    renamed[0]["displayName"] = "Set up"
    with pytest.raises(ValueError, match="displayName"):
        parse_navigation({"core": renamed, "specialist": [], "superseded": []})
    with pytest.raises(ValueError, match="exactly core, specialist and superseded"):
        parse_navigation({"core": _core_navigation(), "specialist": []})
    placements = parse_navigation({"core": _core_navigation(), "specialist": [], "superseded": []})
    assert placements["create-workflow"] == {"category": "core", "tier": "primary", "order": 0}
    assert placements["project-setup"] == {"category": "core", "tier": "primary", "order": 1}
    assert placements["reconciliation"] == {"category": "core", "tier": "primary", "order": CORE.index("reconciliation"), "displayName": "Reconcile a whole undertaking"}
    old = _core_navigation()
    old[CORE.index("reconciliation")]["displayName"] = "Run corpus concordance program"
    prior = parse_navigation({"core": old, "specialist": [], "superseded": []})
    assert prior["reconciliation"]["displayName"] == "Run corpus concordance program"
    old[CORE.index("reconciliation")]["displayName"] = "Another name"
    with pytest.raises(ValueError, match="displayName"):
        parse_navigation({"core": old, "specialist": [], "superseded": []})


def test_workflow_purpose_metadata_reaches_descriptors(tmp_path):
    index = validate_and_build(ROOT)
    workflows = {item["name"]: item for item in index["methods"] if item["kind"] == "workflow"}
    expected_categories = {
        "reconciliation": "Review and validation",
    }
    for name, category in expected_categories.items():
        metadata = workflows[name]["metadata"]
        assert metadata["category"] == category
        assert isinstance(metadata["applicability"], str)
        assert metadata["applicability"].strip()

    root = _fixture_root(tmp_path)
    target_name = CENTRAL[0]
    target = root / "workflows" / target_name / "WORKFLOW.md"
    fixture_metadata = {"category": "Fixture group", "applicability": "Fixture use"}
    target.write_text(
        f"---\nname: {target_name}\ndescription: Fixture\nmetadata:\n"
        "  category: Fixture group\n  applicability: Fixture use\n---\n"
    )
    descriptor = next(item for item in validate_and_build(root)["methods"] if item["name"] == target_name)
    assert descriptor["metadata"] == fixture_metadata


def test_local_skill_keeps_its_project_origin_resources_and_restrictions(tmp_path):
    root = _fixture_root(tmp_path, source="project")
    package = root / ".agents/skills/local-method"
    package.mkdir(parents=True)
    (package / "SKILL.md").write_text("---\nname: local-method\ndescription: Local test skill\n---\n")
    (package / "notes.md").write_text("Project notes")
    tool = root / "tools/inspect.py"
    tool.parent.mkdir()
    tool.write_text("raise RuntimeError('must not run')\n")
    tools = {"commands": ["python3 tools/inspect.py:local/**"], "capabilities": ["read", "bash"]}
    execution = {"schema_version": 1, "compatible_roles": ["TASK"], "tools": tools}
    (package / "execution.json").write_text(json.dumps(execution))
    assert validate_skill_dir(package, root)["valid"]
    index = validate_and_build(root)
    method, = [m for m in index["methods"] if m["kind"] == "skill"]
    reference = {"kind": "skill", "name": "local-method", "source": "project", "sourceRootId": "fixture-project"}
    assert {key: method[key] for key in reference} == reference
    assert method["executionRoleIds"] == ["TASK"]
    assert method["execution"] == {"schemaVersion": 1, "compatibleRoles": ["TASK"], "tools": tools}
    assert method["resources"] == ["SKILL.md", "execution.json", "notes.md"]
    assert not method["central"] and "navigation" not in method and method["compatibility"] == "canonical"
    result = resolve(root, "TASK", methods=[reference], resources=["notes.md"])
    assert result["methods"] == [reference] and result["execution"] == execution
    assert result["context"][-1]["content"] == "Project notes"
    assert result["effective_tools"]["capabilities"] == ["bash", "read"]
    constraints = result["effective_tools"]["commands"]
    assert command_allowed(constraints, "python3", "tools/inspect.py", ["local/file"])
    assert not command_allowed(constraints, "python3", "tools/inspect.py", ["other/file"])
    with pytest.raises(ValueError, match="incompatible"):
        resolve(root, "WORKING_ITEMS", methods=[reference])
    with pytest.raises(ValueError, match="missing or escaping resource"):
        resolve(root, "TASK", methods=[reference], resources=["absent.md"])


def test_absent_skill_execution_inherits_and_empty_roles_deny_all(tmp_path):
    root = _fixture_root(tmp_path)
    skill = root / ".agents/skills/portable"
    skill.mkdir(parents=True)
    (skill / "SKILL.md").write_text("---\nname: portable\ndescription: Portable\n---\n")
    method = next(item for item in validate_and_build(root)["methods"] if item["kind"] == "skill")
    assert method["executionRoleIds"] == ["HELP_HUMAN", "HELPS_HUMANS", "WORKING_ITEMS", "TASK"]
    assert "execution" not in method
    (skill / "execution.json").write_text(json.dumps({"schema_version": 1, "compatible_roles": []}))
    method = next(item for item in validate_and_build(root)["methods"] if item["kind"] == "skill")
    assert method["executionRoleIds"] == []
    assert method["execution"]["compatibleRoles"] == []


def test_malformed_frontmatter_and_optional_workflow_execution(tmp_path):
    root = _fixture_root(tmp_path)
    target = root / "workflows" / CENTRAL[0]
    (target / "WORKFLOW.md").write_text("# no metadata\n")
    with pytest.raises(ValueError, match="frontmatter"):
        validate_and_build(root)
    (target / "WORKFLOW.md").write_text(f"---\nname: {CENTRAL[0]}\ndescription: fixed\n---\n")
    (target / "execution.json").unlink()
    method = next(item for item in validate_and_build(root)["methods"] if item["name"] == CENTRAL[0])
    assert method["executionRoleIds"] == ["HELP_HUMAN", "HELPS_HUMANS", "WORKING_ITEMS", "TASK"]
    assert "execution" not in method
    (target / "execution.json").write_text(json.dumps({"schema_version": 1, "compatible_roles": []}))
    method = next(item for item in validate_and_build(root)["methods"] if item["name"] == CENTRAL[0])
    assert method["executionRoleIds"] == []
    assert method["execution"]["compatibleRoles"] == []
    (target / "execution.json").write_text(json.dumps({"schema_version": 1, "compatible_roles": "TASK"}))
    with pytest.raises(ValueError, match="malformed execution"):
        validate_and_build(root)


def test_resource_symlink_escape_fails(tmp_path):
    root = _fixture_root(tmp_path)
    outside = tmp_path / "outside.txt"
    outside.write_text("outside")
    (root / "workflows" / CENTRAL[0] / "escape.txt").symlink_to(outside)
    with pytest.raises(ValueError, match="escaping resource"):
        validate_and_build(root)


def test_skill_package_symlink_escape_fails(tmp_path):
    root = _fixture_root(tmp_path)
    outside = tmp_path / "outside-skill"
    outside.mkdir()
    (outside / "SKILL.md").write_text("---\nname: escape\ndescription: Outside\n---\n")
    skills = root / ".agents/skills"
    skills.mkdir(parents=True)
    (skills / "escape").symlink_to(outside, target_is_directory=True)
    with pytest.raises(ValueError, match="escaping skill package"):
        validate_and_build(root)


def test_skill_collection_symlink_escape_fails(tmp_path):
    root = _fixture_root(tmp_path)
    outside = tmp_path.parent / f"{tmp_path.name}-outside-skills"
    skill = outside / "portable"
    skill.mkdir(parents=True)
    (skill / "SKILL.md").write_text("---\nname: portable\ndescription: Outside\n---\n")
    (root / ".agents").mkdir()
    (root / ".agents/skills").symlink_to(outside, target_is_directory=True)
    with pytest.raises(ValueError, match="skill collection escapes"):
        validate_and_build(root)


def test_frontmatter_delimiters_are_complete_lines(tmp_path):
    root = _fixture_root(tmp_path)
    target = root / "workflows" / CENTRAL[0] / "WORKFLOW.md"
    target.write_text(f"---\nname: {CENTRAL[0]}\ndescription: before---after\n---\n\n# Body\n")
    method = next(item for item in validate_and_build(root)["methods"] if item["name"] == CENTRAL[0])
    assert method["description"] == "before---after"


def test_method_name_rejects_empty_hyphen_segment(tmp_path):
    root = _fixture_root(tmp_path)
    target = root / "workflows" / CENTRAL[0]
    bad = root / "workflows/a--b"
    target.rename(bad)
    (bad / "WORKFLOW.md").write_text("---\nname: a--b\ndescription: Invalid name\n---\n")
    with pytest.raises(ValueError, match="invalid bundled workflow identity"):
        validate_and_build(root)


def test_method_name_fixture_enforces_length_and_segments():
    from build_workflow_index import NAME_RE
    fixture = json.loads((ROOT / "tools/validation/fixtures/method_discovery_v1.json").read_text())
    for case in fixture["methodNameCases"]:
        assert bool(NAME_RE.fullmatch(case["name"])) is case["valid"]


def test_standalone_validators_share_name_and_deny_all_contract(tmp_path):
    fixture = json.loads((ROOT / "tools/validation/fixtures/method_discovery_v1.json").read_text())
    for case in fixture["methodNameCases"]:
        skill = tmp_path / case["name"]
        skill.mkdir()
        (skill / "SKILL.md").write_text(f"---\nname: {case['name']}\ndescription: Fixture\n---\n")
        assert validate_skill_dir(skill, tmp_path)["valid"] is case["valid"]
    workflow = tmp_path / "deny-all"
    workflow.mkdir()
    (workflow / "WORKFLOW.md").write_text("---\nname: deny-all\ndescription: Fixture\n---\n")
    (workflow / "execution.json").write_text(json.dumps({"schema_version": 1, "compatible_roles": []}))
    assert validate_workflow_dir(workflow, tmp_path)["valid"]


def test_exact_central_refs_and_retired_methods_absent():
    registry = json.loads((ROOT / "agents/registry.json").read_text())
    assert registry["workflow_catalog"] == {
        "schema": "chirality-method-index/v1",
        "catalog": "workflows/catalog.yaml",
        "index": "workflows/index.json",
    }
    index = validate_and_build(ROOT)
    assert index["centralWorkflowNames"] == list(CENTRAL)
    names = {item["name"] for item in index["methods"]}
    assert not {
        "change",
        "chirality-change",
        "evaluate-repository-change",
        "audit-agents",
        "software-code-review",
        "software-defect-diagnosis",
        "software-test-planning",
    } & names
    assert not names & (RETIRED | PRESERVED | RETIRED_SKILLS)


def test_shared_discovery_fixture_contract():
    fixture = json.loads((ROOT / "tools/validation/fixtures/method_discovery_v1.json").read_text())
    assert fixture["precedence"] == ["project", "user", "bundled"]
    collision = next(case for case in fixture["cases"] if case["id"] == "qualified-collision-precedence")
    assert collision["expected"]["selected"]["source"] == "project"
    assert len({candidate["sourceRootId"] for candidate in collision["candidates"]}) == 3
    malformed = next(case for case in fixture["cases"] if case["id"] == "malformed-higher-source-blocks")
    assert malformed["expected"]["selected"] is None
    assert malformed["expected"]["error"] == "MALFORMED_HIGHER_PRECEDENCE"
    for case in fixture["packageYamlCases"]:
        if "expectedError" in case:
            with pytest.raises(Exception, match="duplicate key"):
                parse_yaml_mapping(case["yaml"], case["id"])
        else:
            assert parse_yaml_mapping(case["yaml"], case["id"]) == case["expected"]
    assert next(case for case in fixture["frontmatterDocumentCases"] if case["id"] == "delimiter-substring-preserved")["expectedDescription"] == "before---after"
    assert next(case for case in fixture["methodNameCases"] if case["name"] == "a--b")["valid"] is False
    assert next(case for case in fixture["packageContainmentCases"] if case["id"] == "skill-package-symlink-escape")["expectedError"] == "PACKAGE_OUTSIDE_LIBRARY_ROOT"
    workflow_absent = next(case for case in fixture["workflowExecutionCases"] if case["id"] == "absent-companion-inherits")
    assert workflow_absent["expectedExecutionRoleIds"] == ["HELP_HUMAN", "HELPS_HUMANS", "WORKING_ITEMS", "TASK"]


def test_canonical_skill_has_no_task_specific_companions(tmp_path):
    skill = tmp_path / "skills" / "portable"
    skill.mkdir(parents=True)
    (skill / "SKILL.md").write_text("---\nname: portable\ndescription: Portable skill\n---\n")
    assert validate_skill_dir(skill, tmp_path)["valid"]
    legacy = validate_skill_dir(skill, tmp_path, legacy_task_contract=True)
    assert not legacy["valid"]
    assert any("legacy TASK skill contract" in issue for issue in legacy["issues"])
    (skill / "SKILL.md").write_text(
        "---\nname: portable\ndescription: Portable skill\nmetadata:\n"
        "  chirality-skill-version: '1'\n  chirality-task-profile: NONE\n---\n"
    )
    for name in ("BRIEF_SCHEMA.md", "TOOL_POLICY.md", "QA_CHECKS.md"):
        (skill / name).write_text(f"# {name}\n")
    assert validate_skill_dir(skill, tmp_path, legacy_task_contract=True)["valid"]


def test_bundled_skill_takes_the_library_identity(tmp_path):
    root = _fixture_root(tmp_path)
    skill = root / ".agents/skills/chirality-change"
    skill.mkdir(parents=True)
    (skill / "SKILL.md").write_text("---\nname: chirality-change\ndescription: Fixture skill\n---\n")
    index = validate_and_build(root)
    descriptor = next(item for item in index["methods"] if item["name"] == "chirality-change")
    assert (descriptor["source"], descriptor["sourceRootId"]) == (index["library"]["source"], index["library"]["sourceRootId"])


def test_role_sets_agree_across_registry_validators_resolver_and_fixture():
    import importlib.util
    import build_workflow_index
    import validate_agent_instructions
    import validate_workflow_metadata
    spec = importlib.util.spec_from_file_location("resolve_workflow_for_test", ROOT / "tools/workflow_runtime/resolve_workflow.py")
    resolver = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(resolver)

    roles = json.loads((ROOT / "agents/registry.json").read_text())["roles"]
    known = build_workflow_index.KNOWN_ROLES
    assert tuple(roles) == known
    assert tuple(name for name, _ in validate_agent_instructions.CANONICAL_ROLES) == known
    assert {name: typ for name, typ in validate_agent_instructions.CANONICAL_ROLES} == {name: cfg["type"] for name, cfg in roles.items()}
    assert validate_workflow_metadata.ROLES == set(known)
    legacy = build_workflow_index.LEGACY_DEFAULT_ROLES
    assert legacy == resolver.LEGACY_DEFAULT_ROLES == tuple(name for name in known if name != "INTERLOCUTOR")

    fixture = json.loads((ROOT / "tools/validation/fixtures/method_discovery_v1.json").read_text())
    descriptors = fixture["roleDescriptors"]
    assert tuple(item["id"] for item in descriptors) == known
    for item in descriptors:
        config = roles[item["id"]]
        assert (item["agentType"], item["directEntry"], item["defaultForNewChat"], item["instruction"]) == (
            config["type"], config["direct_entry"], config["default_for_new_chat"], config["instruction"])
    for group in ("workflowExecutionCases", "skillExecutionCases"):
        absent = next(case for case in fixture[group] if case["id"] == "absent-companion-inherits")
        assert absent["expectedExecutionRoleIds"] == list(legacy)


@pytest.mark.parametrize("group", ["workflowExecutionCases", "skillExecutionCases"])
def test_shared_execution_fixture_cases_build_as_declared(tmp_path, group):
    fixture = json.loads((ROOT / "tools/validation/fixtures/method_discovery_v1.json").read_text())
    root = _fixture_root(tmp_path)
    if group == "workflowExecutionCases":
        package, kind, name = root / "workflows" / CENTRAL[0], "workflow", CENTRAL[0]
    else:
        package, kind, name = root / ".agents/skills/fixture-skill", "skill", "fixture-skill"
        package.mkdir(parents=True)
        (package / "SKILL.md").write_text("---\nname: fixture-skill\ndescription: Fixture\n---\n")
    validate = validate_workflow_dir if kind == "workflow" else validate_skill_dir
    reference = {"kind": kind, "name": name}
    for case in fixture[group]:
        companion = package / "execution.json"
        companion.unlink(missing_ok=True)
        if case["executionJson"] is not None:
            companion.write_text(json.dumps(case["executionJson"]))
        assert validate(package, root)["valid"] is ("expectedError" not in case)
        eligible = case.get("expectedExecutionRoleIds")
        if case["id"] == "missing-compatible-roles-is-malformed":
            # Authoring requires the field. The existing single-root resolver permits omission.
            eligible = ["HELP_HUMAN", "HELPS_HUMANS", "WORKING_ITEMS", "TASK"]
        for role in ("HELP_HUMAN", "HELPS_HUMANS", "WORKING_ITEMS", "TASK", "INTERLOCUTOR"):
            if eligible is not None and role in eligible:
                assert resolve(root, role, methods=[reference])["execution"] == (case["executionJson"] or {})
            else:
                with pytest.raises(ValueError, match="malformed" if eligible is None else "incompatible"):
                    resolve(root, role, methods=[reference])
        if "expectedError" in case:
            with pytest.raises(ValueError, match="malformed"):
                validate_and_build(root)
            continue
        method = next(item for item in validate_and_build(root)["methods"] if (item["kind"], item["name"]) == (kind, name))
        assert method["executionRoleIds"] == case["expectedExecutionRoleIds"], case["id"]
        if "expectedExecution" in case:
            assert method.get("execution") == case["expectedExecution"], case["id"]
        if "expectedCommands" in case:
            assert method["execution"]["tools"]["commands"] == case["expectedCommands"], case["id"]


def test_interlocutor_is_a_known_but_not_inherited_method_role(tmp_path):
    workflow = tmp_path / "advisory"
    workflow.mkdir()
    (workflow / "WORKFLOW.md").write_text("---\nname: advisory\ndescription: Fixture\n---\n")
    (workflow / "execution.json").write_text(json.dumps({"schema_version": 1, "compatible_roles": ["INTERLOCUTOR"]}))
    assert validate_workflow_dir(workflow, tmp_path)["valid"]
    (workflow / "execution.json").write_text(json.dumps({"schema_version": 1, "compatible_roles": ["ADVISOR"]}))
    assert not validate_workflow_dir(workflow, tmp_path)["valid"]
    index = validate_and_build(ROOT)
    assert not any("INTERLOCUTOR" in method["executionRoleIds"] for method in index["methods"])


def test_reduction_resolves_only_the_active_packages_with_or_without_an_index(tmp_path):
    """V5. The reviewed identifiers have the same disposition on both selection routes."""
    for folder in ("agents", "workflows", "preserved/workflows", "tools/scope_of_work"):
        shutil.copytree(ROOT / folder, tmp_path / folder, ignore=shutil.ignore_patterns("__pycache__"))
    assert all((tmp_path / "preserved/workflows" / name / "WORKFLOW.md").is_file() for name in PRESERVED)
    index = tmp_path / "workflows/index.json"
    descriptors = json.loads(index.read_text())["methods"]
    assert {(item["kind"], item["name"]) for item in descriptors} == {("workflow", name) for name in ACTIVE}
    for present in (True, False):
        if not present:
            index.unlink()
        for item in descriptors:
            name = item["name"]
            package = tmp_path / "workflows" / name
            files = sorted(path.relative_to(package).as_posix() for path in package.rglob("*") if path.is_file())
            assert item["resources"] == files
            resources = [f for f in files if f not in {"WORKFLOW.md", "execution.json"}]
            result = resolve(tmp_path, item["executionRoleIds"][0], name, resources, {"bindings": {"scope_path": "work"}})
            assert result["methods"] == [{"source": "bundled", "sourceRootId": "chirality-root", "kind": "workflow", "name": name}]
            assert [entry["sha256"] for entry in result["context"][1:]] == [
                hashlib.sha256((package / f).read_bytes()).hexdigest() for f in ["WORKFLOW.md", *resources]
            ]
        for name in RETIRED | PRESERVED:
            with pytest.raises(ValueError, match=f"unknown workflow {name}"):
                resolve(tmp_path, "TASK", workflow=name)
            with pytest.raises(ValueError, match=f"unknown workflow {name}"):
                resolve(tmp_path, "TASK", methods=[f"chirality-root:bundled:workflow:{name}"])
        for name in RETIRED_SKILLS:
            with pytest.raises(ValueError, match=f"unknown skill {name}"):
                resolve(tmp_path, "TASK", methods=[f"chirality-root:bundled:skill:{name}"])


def test_index_check_never_repairs_missing_or_stale_input(tmp_path):
    root = _fixture_root(tmp_path)
    index = root / "workflows/index.json"
    command = [sys.executable, str(ROOT / "tools/validation/build_workflow_index.py"), "--root", str(root)]
    for original in (None, b"{}"):
        if original is not None:
            index.write_bytes(original)
        result = subprocess.run([*command, "--check"], capture_output=True, text=True)
        assert result.returncode == 1 and "stale" in result.stderr
        assert (index.read_bytes() if index.exists() else None) == original
    subprocess.run(command, check=True)
    cache = root / "workflows" / CORE[0] / "tools/__pycache__"
    cache.mkdir(parents=True)
    (cache / "example.cpython-313.pyc").write_bytes(b"local cache")
    subprocess.run([*command, "--check"], check=True)


def test_combining_reader_exposes_qualified_collisions_and_blocks_malformed_winner(tmp_path):
    """I5. A test caller combines real packages. The resolver alone reads one root."""
    project = _fixture_root(tmp_path / "project", "project")
    user = _fixture_root(tmp_path / "user", "user")
    name = "create-workflow"
    (project / "WORKFLOW.md").write_text("Only a document")
    (project / "workflows/WORKFLOW.md").write_text("Also a document")
    for root in (project, user):
        with (root / "workflows" / name / "WORKFLOW.md").open("a") as stream:
            stream.write(f"Origin: {root.name}\n")
    contract = json.loads((ROOT / "workflows/index.json").read_text())
    assert contract["precedence"] == ["project", "user", "bundled"]
    assert contract["discoveryContract"]["malformedHigherPrecedence"] == "block-identity"
    assert contract["discoveryContract"]["collisionHandling"] == "expose-all-qualified-candidates"

    roots = [ROOT, user, project]
    indexes = {root: validate_and_build(root) for root in roots}
    assert {item["name"] for item in indexes[project]["methods"]} == set(CORE)

    def combine(available, qualified=None):
        candidates = []
        for root in available:
            item, = [m for m in indexes[root]["methods"] if m["kind"] == "workflow" and m["name"] == name]
            identity = {key: item[key] for key in ("source", "sourceRootId", "kind", "name")}
            candidates.append((identity, root))
        candidates.sort(key=lambda entry: contract["precedence"].index(entry[0]["source"]))
        selected, root = next(entry for entry in candidates if qualified is None or entry[0] == qualified)
        package = validate_workflow_dir(root / "workflows" / name, root)
        if not package["valid"]:
            raise ValueError(", ".join(package["issues"]))
        return [ref for ref, _ in candidates], resolve(root, "WORKING_ITEMS", methods=[selected])

    origins = [("project", "fixture-project"), ("user", "fixture-user"), ("bundled", "chirality-root")]
    expected = [{"source": s, "sourceRootId": key, "kind": "workflow", "name": name} for s, key in origins]
    for i, root in enumerate(reversed(roots)):
        shown, winner = combine(roots[:3-i])
        assert shown == expected[i:] and winner["methods"] == [expected[i]]
        shown, chosen = combine(roots, expected[i])
        assert shown == expected and chosen["methods"] == [expected[i]]
        assert chosen["context"][1]["content"] == (root / "workflows" / name / "WORKFLOW.md").read_text()
    (project / "workflows" / name / "execution.json").write_text(
        '{"schema_version":1,"compatible_roles":["WORKING_ITEMS","WORKING_ITEMS"]}'
    )
    # Even with the last good index, resolving the winner must fail without a retry.
    with pytest.raises(ValueError, match="malformed compatible_roles"):
        validate_and_build(project)
    with pytest.raises(ValueError, match="malformed compatible_roles"):
        combine(roots)
    shown, chosen = combine(roots, expected[-1])
    assert shown == expected and chosen["methods"] == [expected[-1]]
    (user / "workflows" / name / "WORKFLOW.md").write_text(f"---\nname: {name}\ndescription: ''\n---\n")
    with pytest.raises(ValueError, match="non-empty description"):
        combine([ROOT, user])


def test_legacy_skill_inspection_is_explicit_and_read_only(tmp_path):
    skill = tmp_path / "skills/earlier"
    skill.mkdir(parents=True)
    for filename in ("BRIEF_SCHEMA.md", "TOOL_POLICY.md", "QA_CHECKS.md"):
        (skill / filename).write_text(f"# {filename}\n")
    (tmp_path / "tools").mkdir()
    (tmp_path / "tools/check.py").write_text("raise RuntimeError('not invoked')\n")
    header = ("---\nname: earlier\ndescription: Earlier task skill\n"
              "allowed-tools: 'python3 tools/check.py:*'\nmetadata:\n"
              "  chirality-skill-version: '1'\n  chirality-task-profile: NONE\n---\n")
    entry = skill / "SKILL.md"

    def contents():
        return {p.relative_to(tmp_path): p.read_bytes() if p.is_file() else None for p in tmp_path.rglob("*")}

    def check(valid):
        before = contents()
        result = subprocess.run([sys.executable, str(ROOT / "tools/validation/validate_skill_metadata.py"),
                                 str(skill.parent), "--legacy-task-contract", "--json"], capture_output=True, text=True)
        assert result.returncode == (0 if valid else 1), result.stderr
        assert json.loads(result.stdout)["results"][0]["valid"] is valid
        assert contents() == before

    entry.write_text(header)
    check(True)
    entry.write_text(header.replace("tools/check.py", "tools/absent.py"))
    check(False)
    entry.write_text(header.replace("name: earlier", "name: hidden\nname: earlier"))
    check(False)
    entry.write_text(header)
    (skill / "execution.json").write_text('{"schema_version":1,"compatible_roles":[]}')
    check(False)
    (skill / "execution.json").unlink()
    (skill / "QA_CHECKS.md").unlink()
    check(False)


@pytest.mark.parametrize("kind", ["workflow", "skill"])
def test_malformed_execution_is_never_an_inherited_policy(tmp_path, kind):
    root = _fixture_root(tmp_path)
    if kind == "workflow":
        package, validate = root / "workflows" / CORE[0], validate_workflow_dir
    else:
        package, validate = root / ".agents/skills/local", validate_skill_dir
        package.mkdir(parents=True)
        (package / "SKILL.md").write_text("---\nname: local\ndescription: Local skill\n---\n")
    reference = {"kind": kind, "name": package.name}
    companion = package / "execution.json"
    for raw in (
        '{"schema_version":1,"compatible_roles":["TASK","TASK"]}',
        '{"schema_version":1,"compatible_roles":["TASK","UNKNOWN"]}',
        '{"schema_version":1,"compatible_roles":null}',
        '{"schema_version":1,"compatible_roles":[[]]}',
        '{"schema_version":1,"compatible_roles":[],"compatible_roles":["TASK"]}',
        '{"schema_version":1,"compatible_roles":["TASK"],"tools":{"commands":[],"commands":[]}}',
        '{"schema_version":1,"compatible_roles":["TASK"],"tools":{"commands":["invalid"]}}',
        '{"schema_version":1,"compatible_roles":["TASK"],"tools":{"commands":["python3 tools/missing.py:*"]}}',
    ):
        companion.write_text(raw)
        assert not validate(package, root)["valid"], raw
        with pytest.raises(ValueError):
            validate_and_build(root)
        with pytest.raises(ValueError):
            resolve(root, "TASK", methods=[reference])
    companion.unlink()
    companion.symlink_to(root / "missing.json")
    assert not validate(package, root)["valid"]
    with pytest.raises(ValueError, match="escaping resource"):
        validate_and_build(root)
    with pytest.raises(ValueError, match="escaping resource"):
        resolve(root, "TASK", methods=[reference])
