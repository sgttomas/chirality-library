import pytest
from tools.skill_runtime.normalize_brief import normalize, load_brief


def test_roots_inline_and_explicit_authority(tmp_path):
    scope = tmp_path / "projects/demo/output"
    scope.mkdir(parents=True)
    brief = {
        "ScopePath": "{REPO_ROOT}/projects/demo/output",
        "ApplyEdits": True,
        "AllowedWriteTargets": ["{WORKING_ROOT}/output/result.md"],
        "TaskProfile": "DELIVERABLE_TASK",
    }
    result = normalize(brief, tmp_path, tmp_path, {"Tasks": ["file task"]})
    assert result["WorkingRoot"] == str(tmp_path / "projects/demo")
    assert result["AllowedWriteTargets"] == [str(scope / "result.md")]
    assert result["Tasks"] == ["file task"]
    assert normalize({"ScopePath": str(scope)}, tmp_path, tmp_path)["AllowedWriteTargets"] == []
    with pytest.raises(ValueError, match="disagree"):
        normalize(brief, tmp_path, tmp_path, {"ScopePath": str(tmp_path)})
    with pytest.raises(ValueError, match="OUTSIDE"):
        normalize({**brief, "AllowedWriteTargets": ["{REPO_ROOT}/projects/other/file"]}, tmp_path, tmp_path)


def test_deliverable_path_file_and_readonly(tmp_path):
    (tmp_path / "INIT-TASK.md").write_text(
        "Tasks: [file task]\nApplyEdits: true\nAllowedWriteTargets: [result.md]\n"
    )
    result = load_brief({"DeliverablePath": str(tmp_path), "ApplyEdits": False}, tmp_path, tmp_path)
    assert result["ScopePath"] == str(tmp_path)
    assert result["AllowedWriteTargets"] == []
    assert result["Tasks"] == ["file task"]
    with pytest.raises(ValueError, match="unsupported"):
        normalize({"ScopePath": str(tmp_path), "TaskProfile": "SPECIAL"}, tmp_path, tmp_path)


def test_symlink_write_and_alias_conflict(tmp_path):
    outside = tmp_path.parent / "outside"
    outside.mkdir(exist_ok=True)
    (tmp_path / "link").symlink_to(outside, target_is_directory=True)
    with pytest.raises(ValueError, match="OUTSIDE"):
        normalize(
            {"ScopePath": str(tmp_path), "ApplyEdits": True, "AllowedWriteTargets": ["link/*"]},
            tmp_path,
            tmp_path,
        )
    child = tmp_path / "child"
    child.mkdir()
    with pytest.raises(ValueError, match="conflicting"):
        normalize(
            {"ScopePath": str(child), "WorkingRoot": str(tmp_path), "WORKING_ROOT": str(child)},
            tmp_path,
            tmp_path,
        )


def test_apply_edits_rejects_numeric_boolean(tmp_path):
    for value in (0, 1, "true"):
        with pytest.raises(ValueError, match="boolean"):
            normalize({"ScopePath": str(tmp_path), "ApplyEdits": value}, tmp_path, tmp_path)


def test_file_brief_keeps_delimiter_substrings_and_rejects_duplicate_selections(tmp_path):
    path = tmp_path / "INIT-TASK.md"
    path.write_text("---\nTasks: [before---after]\nSkill: chosen\n---\nFree prose\n")
    inline = {"ScopePath": str(tmp_path)}
    result = load_brief(inline, tmp_path, tmp_path)
    assert result["Tasks"] == ["before---after"] and result["Skill"] == "chosen"
    for raw in ("Skill: first\nSkill: second\n", "methods: [{kind: skill, name: first, name: second}]\n"):
        path.write_text(raw)
        with pytest.raises(ValueError, match="duplicate key"):
            load_brief(inline, tmp_path, tmp_path)


@pytest.mark.parametrize("field", ["Workflow", "workflow", "TaskSkill", "skill", "Methods"])
def test_only_canonical_selection_fields_are_accepted_on_either_surface(tmp_path, field):
    inline = {"ScopePath": "."}
    with pytest.raises(ValueError, match="unsupported brief field"):
        normalize({**inline, field: None}, tmp_path, tmp_path)
    (tmp_path / "INIT-TASK.md").write_text(f"{field}: example\n")
    with pytest.raises(ValueError, match="unsupported brief field"):
        load_brief({**inline, "Skill": "example"}, tmp_path, tmp_path)


@pytest.mark.parametrize(
    "selection",
    [
        {"Skill": None},
        {"Skill": {"name": "example"}},
        {"Skill": "scope/change"},
        {"Skill": "chirality-root:bundled:workflow:scope-change"},
        {"methods": {"kind": "skill", "name": "example"}},
        {"methods": [{"kind": "workflow", "name": "example"}]},
        {"methods": ["example"]},
    ],
)
def test_brief_rejects_malformed_or_obsolete_method_inputs(tmp_path, selection):
    with pytest.raises(ValueError):
        normalize({"ScopePath": ".", **selection}, tmp_path, tmp_path)


def test_file_brief_restrictions_and_selections_cannot_be_silently_replaced(tmp_path):
    for field, original, replacement in (
        ("Skill", "example", "another"),
        ("methods", [{"kind": "skill", "name": "example"}], []),
        ("AllowedTools", [], ["python3 tools/run.py:*"]),
    ):
        with pytest.raises(ValueError, match=f"disagree on {field}"):
            normalize({"ScopePath": ".", field: replacement}, tmp_path, tmp_path, {field: original})


def test_blank_target_and_conflicting_write_denial_cannot_authorize_checkout(tmp_path):
    brief = {"ScopePath": ".", "ApplyEdits": True, "AllowedWriteTargets": [""]}
    with pytest.raises(ValueError, match="non-empty"):
        normalize(brief, tmp_path, tmp_path)
    brief["AllowedWriteTargets"] = ["result.md"]
    with pytest.raises(ValueError, match="ApplyEdits denial"):
        normalize(brief, tmp_path, tmp_path, {"ApplyEdits": False})


@pytest.mark.parametrize("group", ["projects", "domains"])
def test_file_lookup_uses_derived_working_root_before_reading_write_authority(tmp_path, group):
    project = tmp_path / group / "demo"
    project.mkdir(parents=True)
    (tmp_path / "INIT-TASK.md").write_text(
        f"ApplyEdits: true\nAllowedWriteTargets: [{group}/demo/result.md]\n"
    )
    denial = project / "INIT-TASK.md"
    denial.write_text("ApplyEdits: false\n")
    fields = {"ScopePath": f"{group}/demo", "InitTaskPath": "{WORKING_ROOT}/INIT-TASK.md"}
    result = load_brief(fields, tmp_path, tmp_path)
    assert result["InitTaskPath"] == result["file_brief"] == str(denial)
    assert not result["AllowedWriteTargets"]
    denial.write_text('WorkingRoot: "{REPO_ROOT}"\n')
    with pytest.raises(ValueError, match="differs from the file read"):
        load_brief(fields, tmp_path, tmp_path)


def test_implicit_assignment_cannot_load_authority_through_link_outside_project(tmp_path):
    project = tmp_path / "projects/demo"
    project.mkdir(parents=True)
    external = tmp_path / "INIT-TASK.md"
    external.write_text("ApplyEdits: true\nAllowedWriteTargets: [projects/demo/result.md]\n")
    (project / "INIT-TASK.md").symlink_to(external)
    with pytest.raises(ValueError, match="outside working root"):
        load_brief({"ScopePath": "projects/demo"}, tmp_path, tmp_path)
