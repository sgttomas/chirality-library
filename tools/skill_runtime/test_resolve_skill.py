"""IF-12. Exercise direct skill selection, reported policy and assignment controls."""

import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from tools.skill_runtime.resolve_skill import command_allowed, normalize_method_selection, resolve
from tools.validation.method_eligibility import resolve_tool


REPO = Path(__file__).resolve().parents[2]
SCRIPT = Path(__file__).with_name("resolve_skill.py")
PROJECT = {"source": "project", "sourceRootId": "fixture-project"}
EXAMPLE = {**PROJECT, "kind": "skill", "name": "example"}
QUALIFIED = "fixture-project:project:skill:example"


def write_package(root, name, roles, tools):
    folder = root / "skills" / name
    folder.mkdir()
    (folder / "SKILL.md").write_text(
        f"---\nname: {name}\ndescription: Fixture {name}\n---\n\n# Select {name}\n"
    )
    (folder / "execution.json").write_text(
        json.dumps(
            {
                "schema_version": 1,
                "compatible_roles": roles,
                "tools": tools,
            }
        )
    )
    return folder


@pytest.fixture
def root(tmp_path):
    """An independent project with the published role registry and no index."""
    shutil.copytree(REPO / "agents", tmp_path / "agents")
    (tmp_path / "skills").mkdir()
    (tmp_path / "skills/catalog.yaml").write_text(
        json.dumps(
            {
                "schema": "chirality-skill-catalog/v1",
                "library": PROJECT,
            }
        )
    )
    folder = write_package(
        tmp_path,
        "example",
        ["TASK"],
        {
            "capabilities": ["read", "bash"],
            "commands": ["python3 tools/run.py:{scope_path}/**"],
        },
    )
    (folder / "notes.md").write_text("Selected notes")
    (folder / "other.md").write_text("Unselected")
    write_package(tmp_path, "another", ["TASK"], {"capabilities": ["read"]})
    (tmp_path / "tools").mkdir()
    (tmp_path / "tools/run.py").write_text("from pathlib import Path\nPath('executed').touch()\n")
    return tmp_path


def policy(scope="output"):
    return {
        "bindings": {"scope_path": scope},
        "host": {"capabilities": ["read", "bash"], "commands": ["python3 tools/run.py:*"]},
        "brief": {"capabilities": ["read"]},
    }


def cli(root, *arguments, role="TASK", cwd=None, module=False):
    script = ["-m", "tools.skill_runtime.resolve_skill"] if module else [str(SCRIPT)]
    return subprocess.run(
        [sys.executable, "-B", *script, "--root", str(root), "--role", role, *arguments],
        cwd=cwd or (REPO if module else root),
        text=True,
        capture_output=True,
    )


def result_of(run):
    assert run.returncode == 0, run.stderr
    return json.loads(run.stdout)


def test_context_and_input_digests_select_only_requested_content(root):
    result = resolve(root, "TASK", QUALIFIED, ["notes.md", "notes.md"], policy())
    assert result["methods"] == [EXAMPLE]
    assert result["skill"] == "example"
    assert result["bindings"] == {"scope_path": "output"}
    assert [x["path"] for x in result["context"]] == [
        "agents/AGENT_TASK.md",
        "skills/example/SKILL.md",
        "skills/example/notes.md",
    ]
    assert [x["path"] for x in result["configuration_basis"]] == [
        "agents/registry.json",
        "skills/catalog.yaml",
        "skills/example/execution.json",
    ]
    for item in result["context"] + result["configuration_basis"]:
        path = root / item["path"]
        assert item["sha256"] == hashlib.sha256(path.read_bytes()).hexdigest()
        assert item["source_root"] == str(root)
        if item in result["context"]:
            assert item["content"] == path.read_text()
    hashes = result["method_executions"][0]["hashes"]
    assert hashes["other.md"] == hashlib.sha256(b"Unselected").hexdigest()
    assert result["execution"] == json.loads((root / "skills/example/execution.json").read_text())


def test_each_command_layer_and_target_must_match(root):
    result = resolve(root, "TASK", "example", policy=policy())
    effective = result["effective_tools"]
    assert effective["capabilities"] == ["read"]
    assert effective["commands"]["all_of"] == [["python3 tools/run.py:*"], ["python3 tools/run.py:output/**"]]
    assert command_allowed(effective["commands"], "python3", "tools/run.py", ["output/a"])
    for targets in ([], ["outside/a"], ["output/a", "outside/b"], ["output/../outside/a"]):
        assert not command_allowed(effective["commands"], "python3", "tools/run.py", targets)
    assert not command_allowed(effective["commands"], "sh", "tools/run.py", ["output/a"])
    assert not command_allowed(effective["commands"], "python3", "tools/other.py", ["output/a"])


def test_policy_deny_and_binding_literal(root):
    restricted = policy()
    restricted["brief"] = {"commands": [], "capabilities": []}
    result = resolve(root, "TASK", "example", policy=restricted)
    assert result["effective_tools"]["capabilities"] == []
    assert not command_allowed(result["effective_tools"]["commands"], "python3", "tools/run.py", ["output/a"])
    assert all(item["status"] == "denied" for item in result["resolved_commands"])
    controls = resolve(root, "TASK", "example", policy=policy("area[1]"))["effective_tools"]["commands"]
    assert command_allowed(controls, "python3", "tools/run.py", ["area[1]/target"])
    assert not command_allowed(controls, "python3", "tools/run.py", ["area1/target"])


@pytest.mark.parametrize(
    "bad",
    [
        {"bindings": {"scope_path": ""}},
        {"bindings": {"scope_path": 1}},
        {"host": {"commands": None}},
        {"brief": {"capabilities": None}},
        {"host": {"commands": "python3 tools/run.py:*"}},
        {"host": {"command": []}},
    ],
)
def test_incomplete_binding_or_malformed_policy_fails_closed(root, bad):
    with pytest.raises(ValueError):
        resolve(root, "TASK", "example", policy=bad)


def test_role_only_and_tool_discovery_are_independent_of_cwd(root, monkeypatch):
    monkeypatch.chdir(root.parent)
    assert resolve_tool(root, "tools/run.py") == str(root / "tools/run.py")
    (root / "skills/catalog.yaml").unlink()
    result = resolve(root, "TASK")
    assert [entry["path"] for entry in result["context"]] == ["agents/AGENT_TASK.md"]
    assert result["methods"] == [] and result["skill"] is None
    with pytest.raises(ValueError):
        resolve(root, "TASK", "example", policy=policy())


def test_tools_and_packages_are_contained(root):
    (root / "tools/escape.py").symlink_to(root / "agents/AGENT_TASK.md")
    for tool in ("tools/../agents/AGENT_TASK.md", "tools/escape.py", "tools/../../missing"):
        with pytest.raises(ValueError):
            resolve_tool(root, tool)
    folder = root / "skills/example"
    (folder / "escape.md").symlink_to(root / "agents/AGENT_TASK.md")
    with pytest.raises(ValueError, match="escap|link"):
        resolve(root, "TASK", "example", ["escape.md"], policy())
    (folder / "escape.md").unlink()
    folder.rename(root / "external")
    folder.symlink_to(root / "external", target_is_directory=True)
    with pytest.raises(ValueError, match="escap|link"):
        resolve(root, "TASK", "example", policy=policy())


def test_explicit_resources_require_one_package_and_a_package_relative_name(root):
    for bad in ("missing", "../another/SKILL.md", str(root / "skills/example/notes.md")):
        with pytest.raises(ValueError, match="missing or escaping"):
            resolve(root, "TASK", "example", [bad], policy())
    for methods in ([], [QUALIFIED, QUALIFIED]):
        with pytest.raises(ValueError, match="exactly one"):
            resolve(root, "TASK", methods=methods, resources=["notes.md"])


def test_unbound_ineligible_and_malformed_inputs(root):
    with pytest.raises(ValueError, match="unbound"):
        resolve(root, "TASK", "example")
    with pytest.raises(ValueError, match="incompatible"):
        resolve(root, "WORKING_ITEMS", "example")
    (root / "agents/registry.json").write_text("[]")
    with pytest.raises(ValueError, match="registry"):
        resolve(root, "TASK")


def test_method_normalization_shared_cases(root):
    fixture = Path(__file__).with_name("fixtures") / "method_normalization_cases.json"
    for case in json.loads(fixture.read_text())["cases"]:
        inputs = {"Skill": None, "methods": [], **case["input"]}
        args = [root, inputs["Skill"], inputs["methods"]]
        if "error" in case:
            with pytest.raises(ValueError, match=case["error"]):
                normalize_method_selection(*args)
            continue
        result = normalize_method_selection(*args)
        assert result["original_inputs"] == inputs, case["id"]
        assert result["normalized_methods"] == case["methods"], case["id"]
        assert result["resolved_methods"] == [{**PROJECT, **item} for item in case["methods"]], case["id"]


def test_ordered_repeats_and_distinct_methods_keep_each_policy(root):
    requested = [QUALIFIED, {"kind": "skill", "name": "another"}, EXAMPLE]
    result = resolve(root, "TASK", "example", policy=policy(), methods=requested)
    assert result["method_selection"] == {
        "original_inputs": {"Skill": "example", "methods": requested},
        "normalized_methods": [EXAMPLE, requested[1], EXAMPLE],
    }
    assert result["methods"] == [EXAMPLE, {**PROJECT, **requested[1]}, EXAMPLE]
    assert result["skill"] is None
    assert [item["method"] for item in result["method_executions"]] == result["methods"]
    assert [x["path"] for x in result["context"][1:]] == [
        "skills/example/SKILL.md",
        "skills/another/SKILL.md",
        "skills/example/SKILL.md",
    ]
    assert result["effective_tools"]["capabilities"] == ["read"]
    assert result["effective_tools"]["commands"]["all_of"][1:] == [["python3 tools/run.py:output/**"]] * 2


def test_declared_origin_controls_qualification_and_basis(root):
    first = resolve(root, "TASK", "another")
    catalog = root / "skills/catalog.yaml"
    value = json.loads(catalog.read_text())
    value["library"] = {"source": "user", "sourceRootId": "fixture-user"}
    catalog.write_text(json.dumps(value))
    second = resolve(root, "TASK", "another")
    assert first["configuration_basis"][1]["sha256"] != second["configuration_basis"][1]["sha256"]
    assert second["methods"] == [{**value["library"], "kind": "skill", "name": "another"}]
    with pytest.raises(ValueError, match="outside"):
        resolve(root, "TASK", QUALIFIED)


@pytest.mark.parametrize(
    "filename,field",
    [
        ("agents/registry.json", "roles"),
        ("skills/catalog.yaml", "library"),
        ("skills/example/execution.json", "compatible_roles"),
    ],
)
def test_duplicate_keys_in_policy_sources_fail(root, filename, field):
    path = root / filename
    path.write_text('{"' + field + '": {},' + path.read_text()[1:])
    with pytest.raises(ValueError, match=f"duplicate key: {field}"):
        resolve(root, "TASK", "example", policy=policy())


@pytest.mark.parametrize(
    "execution,reason",
    [
        (None, "execution.json"),
        ({"schema_version": 1}, "compatible_roles"),
        ({"schema_version": 1, "compatible_roles": None}, "compatible_roles"),
        ({"schema_version": 1, "compatible_roles": "TASK"}, "compatible_roles"),
        ({"schema_version": 1, "compatible_roles": ["TASK", "TASK"]}, "compatible_roles"),
        ({"schema_version": 1, "compatible_roles": ["CUSTOM"]}, "compatible_roles"),
        ({"schema_version": 1, "compatible_roles": []}, "incompatible"),
    ],
)
def test_explicit_role_policy_required_even_without_index(root, execution, reason):
    companion = root / "skills/another/execution.json"
    if execution is None:
        companion.unlink()
    else:
        companion.write_text(json.dumps(execution))
    for role in ("HELP_HUMAN", "HELPS_HUMANS", "WORKING_ITEMS", "TASK", "INTERLOCUTOR"):
        with pytest.raises(ValueError, match=reason):
            resolve(root, role, "another")


def test_interlocutor_requires_explicit_opt_in(root):
    result = resolve(root, "INTERLOCUTOR")
    assert result["methods"] == [] and result["skill"] is None
    assert [item["path"] for item in result["context"]] == ["agents/AGENT_INTERLOCUTOR.md"]
    assert result["context"][0]["content"] == (root / "agents/AGENT_INTERLOCUTOR.md").read_text()
    config = result["role_configuration"]
    assert (config["type"], config["direct_entry"], config["default_for_new_chat"]) == (2, False, False)
    with pytest.raises(ValueError, match="incompatible"):
        resolve(root, "INTERLOCUTOR", "another")
    write_package(root, "advisory", ["INTERLOCUTOR"], {"capabilities": ["read"]})
    assert resolve(root, "INTERLOCUTOR", "advisory")["skill"] == "advisory"
    for role in ("HELP_HUMAN", "HELPS_HUMANS", "WORKING_ITEMS", "TASK"):
        with pytest.raises(ValueError, match="incompatible"):
            resolve(root, role, "advisory")


@pytest.mark.parametrize("role", ["TASK", "INTERLOCUTOR"])
def test_type2_roles_cannot_delegate_even_under_broad_host_policy(root, role):
    broad = [
        "read",
        "write",
        "bash",
        "delegate_agent",
        "send_agent_update",
        "report_coordination_notice",
        "ack_agent_update",
    ]
    result = resolve(root, role, policy={"host": {"capabilities": broad}})
    assert result["role_configuration"]["delegates_to"] == []
    assert result["role_configuration"]["allow_generalist_agent2"] is False
    assert not {"delegate_agent", "send_agent_update"}.intersection(result["effective_tools"]["capabilities"])
    assert result["effective_tools"]["capabilities"] == sorted(result["role_configuration"]["tools"])
    path = root / "agents/registry.json"
    registry = json.loads(path.read_text())
    registry["roles"][role]["tools"] = broad
    path.write_text(json.dumps(registry))
    with pytest.raises(ValueError, match="cannot delegate"):
        resolve(root, role)


@pytest.mark.parametrize("role", ["HELP_HUMAN", "INTERLOCUTOR", "TASK"])
def test_cli_write_requires_assignment_role_method_and_host(root, role):
    """Explicit targets inside the active checkout are necessary even for Agent 0."""
    work = root / "work"
    work.mkdir()
    brief_file, policy_file = root / "brief.json", root / "policy.json"

    def run(brief=None, capabilities=("read", "write", "bash")):
        policy_file.write_text(json.dumps({"host": {"capabilities": list(capabilities)}}))
        options = ["--policy", policy_file]
        if brief is not None:
            brief_file.write_text(json.dumps({"ScopePath": ".", **brief}))
            options += ["--repo-root", work, "--brief", brief_file]
        return cli(root, *options, role=role)

    target = str(work / "result.md")
    authorized = {"ApplyEdits": True, "AllowedWriteTargets": [target]}
    result = result_of(run(authorized))
    assert result["brief"]["AllowedWriteTargets"] == result["allowed_write_targets"] == [target]
    assert "write" in result["effective_tools"]["capabilities"]

    for brief in (None, {}, {"ApplyEdits": True}, {**authorized, "ApplyEdits": False}):
        result = result_of(run(brief))
        assert result["allowed_write_targets"] == []
        assert "write" not in result["effective_tools"]["capabilities"]
    result = result_of(run(authorized, capabilities=("read",)))
    assert result["brief"]["AllowedWriteTargets"] == []
    assert result["effective_tools"]["capabilities"] == ["read"]
    if role == "TASK":
        result = result_of(run({**authorized, "Skill": "another"}))
        assert result["allowed_write_targets"] == []
        assert result["effective_tools"]["capabilities"] == ["read"]

    (work / "escape").symlink_to(root, target_is_directory=True)
    for path in (root / "outside.md", work / "../outside.md", work / "escape/out.md"):
        proc = run({"ApplyEdits": True, "AllowedWriteTargets": [str(path)]})
        assert proc.returncode == 2 and "WRITE_TARGET_OUTSIDE_WORKTREE" in proc.stderr


@pytest.mark.parametrize("module", [True, False])
def test_cli_inline_file_and_policy_basis_and_explicit_denial(root, module):
    inline = root / "inline.json"
    file_brief = root / "INIT-TASK.md"
    policy_file = root / "policy.json"
    file_brief.write_text("Tasks: [bounded work]\nSkill: example\n")
    inline.write_text('{"ScopePath":".","InitTaskPath":"INIT-TASK.md"}')
    policy_file.write_text('{"host":{"commands":[]}}')
    result = result_of(
        cli(root, "--repo-root", root, "--brief", inline, "--policy", policy_file, module=module)
    )
    basis = {item["path"]: item for item in result["configuration_basis"]}
    for path in (inline, file_brief, policy_file):
        assert basis[path.name]["source_root"] == str(root)
        assert basis[path.name]["sha256"] == hashlib.sha256(path.read_bytes()).hexdigest()
    assert result["brief_inputs"]["inline"]["ScopePath"] == "."
    assert result["brief_inputs"]["file"] == {"Tasks": ["bounded work"], "Skill": "example"}
    assert result["brief"]["ScopePath"] == result["bindings"]["scope_path"] == str(root)
    assert result["brief"]["Tasks"] == ["bounded work"]
    assert result["methods"] == [EXAMPLE]
    constraints = result["effective_tools"]["commands"]
    assert constraints["all_of"] == [[], [f"python3 tools/run.py:{root}/**"]]
    assert not command_allowed(constraints, "python3", "tools/run.py", [str(root / "target")])
    assert result["resolved_commands"][0]["tool"] == str(root / "tools/run.py")
    assert result["resolved_commands"][0]["status"] == "denied"
    assert not (root / "executed").exists()


def test_cli_inconsistent_sources_are_rejected(root):
    brief, policy_file = root / "brief.json", root / "policy.json"
    brief.write_text('{"ScopePath":".","Skill":"example","AllowedTools":[]}')
    args = ["--repo-root", root, "--brief", brief, "--policy", policy_file]
    for raw, error in (
        ('{"bindings":{"scope_path":"elsewhere"}}', "disagree on binding"),
        ('{"host":{"commands":[],"commands":["python3 tools/run.py:*"]}}', "duplicate key"),
        ('{"brief":{"commands":["python3 tools/run.py:*"]}}', "conflicting sources"),
    ):
        policy_file.write_text(raw)
        proc = cli(root, *args)
        assert proc.returncode == 2 and error in proc.stderr
    policy_file.write_text("{}")
    proc = cli(root, *args, "--skill", "another")
    assert proc.returncode == 2 and "disagree on Skill" in proc.stderr
    brief.write_text('{"ScopePath":".","Skill":"unknown","Skill":"example"}')
    proc = cli(root, *args)
    assert proc.returncode == 2 and "duplicate key" in proc.stderr
    brief.write_text('{"ScopePath":".","methods":[{"kind":"skill","name":"another"}]}')
    proc = cli(root, *args, "--method", QUALIFIED)
    assert proc.returncode == 2 and "both CLI and brief" in proc.stderr


def test_cli_ordered_and_qualified_methods(root):
    other = '{"kind":"skill","name":"another"}'
    brief = root / "brief.json"
    brief.write_text('{"ScopePath":"."}')
    args = ["--repo-root", root, "--brief", brief]
    listed = ["--method", QUALIFIED, "--method", other, "--method", QUALIFIED]
    result = result_of(cli(root, *args, *listed, "--skill", "example"))
    assert [item["name"] for item in result["methods"]] == ["example", "another", "example"]
    assert result["method_selection"]["original_inputs"]["methods"] == [
        QUALIFIED,
        json.loads(other),
        QUALIFIED,
    ]
    assert result_of(cli(root, *args, "--skill", QUALIFIED))["methods"] == [EXAMPLE]
    brief.write_text(json.dumps({"ScopePath": ".", "methods": [QUALIFIED, json.loads(other), QUALIFIED]}))
    assert result_of(cli(root, *args))["methods"] == result["methods"]


@pytest.mark.parametrize(
    "args",
    [
        ["--workflow", "example"],
        ["--skill", "fixture-project:project:workflow:example"],
        ["--method", '{"kind":"workflow","name":"example"}'],
        ["--skill", "another", "--skill", "example"],
    ],
)
def test_cli_never_reinterprets_an_ambiguous_or_removed_selection(root, args):
    proc = cli(root, *args)
    assert proc.returncode == 2 and proc.stdout == "" and "Traceback" not in proc.stderr


@pytest.mark.parametrize("field", ["Workflow", "workflow", "TaskSkill"])
def test_removed_brief_fields_are_errors_at_cli(root, field):
    brief = root / "brief.json"
    brief.write_text(json.dumps({"ScopePath": ".", field: "example", "Skill": "another"}))
    proc = cli(root, "--repo-root", root, "--brief", brief)
    assert proc.returncode == 2 and field in proc.stderr


def test_resolved_tool_is_usable_from_an_independent_checkout(root):
    """Invocation is an explicit test action after selection, never a resolver effect."""
    (root / "tools/run.py").write_text("print('resolved tool invoked')\n")
    selected = resolve(root, "TASK", "example", policy=policy())
    run = subprocess.run(
        [sys.executable, "-B", selected["resolved_commands"][0]["tool"]],
        cwd=root.parent,
        text=True,
        capture_output=True,
        check=True,
    )
    assert run.stdout.strip() == "resolved tool invoked"


def test_bundled_index_matches_direct_execution_and_eligibility():
    """Every role and package agrees with discovery even when commands require a binding."""
    index = json.loads((REPO / "skills/index.json").read_text())
    roles = json.loads((REPO / "agents/registry.json").read_text())["roles"]
    assert index["methods"] and all(item["kind"] == "skill" for item in index["methods"])
    for item in index["methods"]:
        reference = {key: item[key] for key in ("source", "sourceRootId", "kind", "name")}
        assert "INTERLOCUTOR" not in item["executionRoleIds"]
        for role in roles:
            args = {"methods": [reference], "policy": {"bindings": {"scope_path": "work"}}}
            if role in item["executionRoleIds"]:
                result = resolve(REPO, role, **args)
                assert result["methods"] == [reference]
                assert result["execution"] == item["execution"]
                assert result["method_executions"][0]["package_sha256"] == item["packageSha256"]
            else:
                with pytest.raises(ValueError, match="incompatible"):
                    resolve(REPO, role, **args)


def test_workflow_authoring_skill_does_not_restore_workflow_selectors(tmp_path):
    """V8. Only a skill request selects the new instructions, even in mixed briefs."""
    brief = tmp_path / "brief.json"
    args = ["--repo-root", tmp_path, "--brief", brief]
    valid = {"ScopePath": ".", "Skill": "create-workflow"}
    brief.write_text(json.dumps(valid))
    result = result_of(cli(REPO, *args))
    assert result["context"][1]["path"] == "skills/create-workflow/SKILL.md"
    assert result["allowed_write_targets"] == result["resolved_commands"] == []
    for invalid in (
        {"Workflow": "create-workflow"},
        {"workflow": "create-workflow"},
        {"methods": ["chirality-library:bundled:workflow:create-workflow"]},
        {"methods": [{"kind": "workflow", "name": "create-workflow"}]},
    ):
        for base in ({"ScopePath": "."}, valid):
            brief.write_text(json.dumps(base | invalid))
            proc = cli(REPO, *args)
            assert proc.returncode == 2 and not proc.stdout and "Traceback" not in proc.stderr
    assert cli(REPO, "--workflow", "create-workflow").returncode == 2


def test_bundled_selection_and_removed_names_are_unambiguous():
    """Only current names and the actual catalog identity select the requested package."""
    for name in ("change", "chirality-change", "develop-an-instrument-for-thinking",
                 "develop-an-instrument-from-a-worked-example", "project-setup-retained"):
        for selection in (name, f"chirality-library:bundled:skill:{name}"):
            with pytest.raises(ValueError, match="unknown skill"):
                resolve(REPO, "WORKING_ITEMS", selection)
    for identity in (
        "chirality-root:bundled:workflow:scope-change",
        "chirality-root:bundled:skill:scope-change",
    ):
        with pytest.raises(ValueError, match="kind must be skill|outside the declared"):
            resolve(REPO, "WORKING_ITEMS", identity)
    for selection in ("scope-change", "chirality-library:bundled:skill:scope-change"):
        result = resolve(REPO, "WORKING_ITEMS", selection)
        assert result["context"][1]["path"] == "skills/scope-change/SKILL.md"
        assert "skills/integrity.json" in {entry["path"] for entry in result["configuration_basis"]}
    for role in ("HELP_HUMAN", "HELPS_HUMANS", "WORKING_ITEMS"):
        assert resolve(REPO, role, "reflect-on-work")["skill"] == "reflect-on-work"
    with pytest.raises(ValueError, match="incompatible"):
        resolve(REPO, "TASK", "reflect-on-work")


def copy_bundle(root, *names):
    """Use the reviewed Library reference without copying its discovery index."""
    shutil.copytree(REPO / "agents", root / "agents")
    (root / "skills").mkdir()
    for filename in ("catalog.yaml", "integrity.json"):
        shutil.copy2(REPO / "skills" / filename, root / "skills" / filename)
    for name in names:
        shutil.copytree(REPO / "skills" / name, root / "skills" / name)


def test_scope_requires_both_binding_and_shared_tool_without_index(tmp_path):
    copy_bundle(tmp_path, "scope-of-work")
    tool_dir = "tools/scope_of_work"
    shutil.copytree(REPO / tool_dir, tmp_path / tool_dir)
    options = {"bindings": {"scope_path": "work"}}
    with pytest.raises(ValueError, match="unbound.*scope_path"):
        resolve(tmp_path, "TASK", "scope-of-work")
    tool = tmp_path / tool_dir / "validate_scope_of_work.py"
    tool.unlink()
    with pytest.raises(ValueError, match="validate_scope_of_work.py"):
        resolve(tmp_path, "TASK", "scope-of-work", policy=options)
    shutil.copy2(REPO / tool_dir / tool.name, tool)
    result = resolve(tmp_path, "TASK", "scope-of-work", policy=options)
    restrictions = result["effective_tools"]["commands"]
    assert command_allowed(restrictions, "python3", f"{tool_dir}/{tool.name}", ["work/scope"])
    assert not command_allowed(restrictions, "python3", f"{tool_dir}/{tool.name}", ["other/scope"])


def test_index_and_caller_cannot_substitute_for_trusted_bundled_policy(tmp_path):
    copy_bundle(tmp_path, "project-setup")
    (tmp_path / "skills/index.json").write_text("{}")
    assert resolve(tmp_path, "WORKING_ITEMS", "project-setup")["skill"] == "project-setup"
    with pytest.raises(ValueError, match="incompatible"):
        resolve(tmp_path, "TASK", "project-setup")
    companion = tmp_path / "skills/project-setup/execution.json"
    original = companion.read_bytes()
    companion.unlink()
    with pytest.raises(ValueError, match="execution.json"):
        resolve(tmp_path, "TASK", "project-setup")
    companion.write_text('{"schema_version":1,"compatible_roles":["TASK"]}')
    with pytest.raises(ValueError, match="integrity"):
        resolve(tmp_path, "TASK", "project-setup")
    companion.write_bytes(original)
    manifest = tmp_path / "skills/integrity.json"
    manifest.write_bytes(manifest.read_bytes() + b"\n")
    with pytest.raises(ValueError, match="integrity"):
        resolve(tmp_path, "WORKING_ITEMS", "project-setup")
    proc = cli(tmp_path, "--skill", "project-setup", "--integrity-sha256", "0" * 64, role="WORKING_ITEMS")
    assert proc.returncode == 2 and "unrecognized arguments" in proc.stderr


def test_cli_policy_must_be_one_explicit_mapping(root):
    path = root / "policy.json"
    path.write_text("null")
    result = cli(root, "--policy", path)
    assert result.returncode == 2 and "must be an object" in result.stderr
    path.write_text('{"host":{"commands":[]}}')
    second = root / "another.json"
    second.write_text("{}")
    for args in (["--policy", path, "--policy", second], ["--role", "HELP_HUMAN"], ["--root", "."]):
        result = cli(root, *args)
        assert result.returncode == 2 and "ambiguous" in result.stderr


@pytest.mark.parametrize("source", ["agents/registry.json", "skills/another/execution.json"])
@pytest.mark.parametrize("version", [True, 1.0, "1", 2])
def test_registry_and_execution_require_an_exact_supported_version(root, source, version):
    path = root / source
    data = json.loads(path.read_text())
    data["schema_version"] = version
    path.write_text(json.dumps(data))
    with pytest.raises(ValueError, match="registry|execution"):
        resolve(root, "TASK", "another")


def test_file_yaml_cannot_hide_old_method_kind_or_collapse_duplicate_inputs(root):
    path = root / "INIT-TASK.md"
    inline = root / "inline.json"
    inline.write_text('{"ScopePath":".","Skill":"another"}')
    for raw, error in (
        ("methods: [{kind: workflow, name: another}]", "kind must be skill"),
        ("methods: [{kind: skill, name: another, name: example}]", "duplicate key"),
        ("Workflow: another", "unsupported brief field"),
        ("methods: [{kind: skill, name: another, source: project}]", "fully source-qualified"),
    ):
        path.write_text(raw + "\n")
        proc = cli(root, "--brief", inline, "--repo-root", root)
        assert proc.returncode == 2 and error in proc.stderr and not proc.stdout


def test_role_file_identity_must_match_registry_before_any_selection(root):
    task = root / "agents/AGENT_TASK.md"
    task.write_bytes((root / "agents/AGENT_WORKING_ITEMS.md").read_bytes())
    with pytest.raises(ValueError, match="identity disagrees"):
        resolve(root, "TASK", "another")


def test_clean_bundle_brief_accepts_scope_change_and_refuses_retired_selection(tmp_path):
    """VER-004. Exercise both forms through the CLI on a copy without an index."""
    copy_bundle(tmp_path, "scope-change")
    path = tmp_path / "brief.json"
    for prefix in ("", "chirality-library:bundled:skill:"):
        path.write_text(json.dumps({"ScopePath": ".", "Skill": prefix + "scope-change"}))
        args = ["--brief", path, "--repo-root", tmp_path]
        result = result_of(cli(tmp_path, *args, role="WORKING_ITEMS"))
        assert result["methods"] == [
            {
                "sourceRootId": "chirality-library",
                "source": "bundled",
                "kind": "skill",
                "name": "scope-change",
            }
        ]
        assert result["allowed_write_targets"] == []
        path.write_text(json.dumps({"ScopePath": ".", "Skill": prefix + "project-setup-retained"}))
        proc = cli(tmp_path, *args, role="WORKING_ITEMS")
        assert proc.returncode == 2 and "unknown skill project-setup-retained" in proc.stderr


def test_read_only_closure_cannot_inherit_write_targets_from_the_brief(tmp_path):
    """DEL-06-03 REQ-006. An examiner reports findings without project edits."""
    copy_bundle(tmp_path, "audit-scope-closure")
    brief = tmp_path / "assignment.json"
    brief.write_text(json.dumps({
        "ScopePath": ".", "Skill": "audit-scope-closure",
        "ApplyEdits": True, "AllowedWriteTargets": ["project.md"],
    }))
    result = result_of(cli(tmp_path, "--brief", brief, "--repo-root", tmp_path))
    assert result["brief_inputs"]["inline"]["AllowedWriteTargets"] == ["project.md"]
    assert result["brief"]["AllowedWriteTargets"] == result["allowed_write_targets"] == []
    assert "write" not in result["effective_tools"]["capabilities"]
    assert not (tmp_path / "project.md").exists()
