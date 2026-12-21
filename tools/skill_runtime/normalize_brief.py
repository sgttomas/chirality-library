#!/usr/bin/env python3
"""Normalize structured briefs without granting host permissions."""

from importlib.util import find_spec
from pathlib import Path

from tools.validation.method_eligibility import SOURCE_ROOT_ID, SOURCES
from tools.validation.skill_package import NAME_RE

PATH_FIELDS = (
    "ScopePath",
    "DeliverablePath",
    "InitTaskPath",
    "INIT_TASK_PATH",
    "WorkingRoot",
    "WORKING_ROOT",
)


def parse_method_reference(value, *, shorthand=False):
    """Only Skill accepts a bare name. Every other reference names its kind."""
    if isinstance(value, str):
        if shorthand and ":" not in value:
            reference = {"kind": "skill", "name": value}
        else:
            parts = value.split(":")
            if len(parts) != 4:
                raise ValueError("expected sourceRootId:source:skill:name")
            reference = dict(zip(("sourceRootId", "source", "kind", "name"), parts))
    elif not shorthand and isinstance(value, dict):
        reference = dict(value)
    else:
        raise ValueError(
            "Skill must be a string" if shorthand else "expected a method object or qualified identity"
        )

    if set(reference) not in ({"kind", "name"}, {"sourceRootId", "source", "kind", "name"}):
        raise ValueError("method reference must be unqualified or fully source-qualified")
    if reference["kind"] != "skill":
        raise ValueError("method kind must be skill")
    if not isinstance(reference["name"], str) or not NAME_RE.fullmatch(reference["name"]):
        raise ValueError("invalid skill name")
    if "source" in reference and (
        reference["source"] not in SOURCES
        or not isinstance(reference["sourceRootId"], str)
        or not SOURCE_ROOT_ID.fullmatch(reference["sourceRootId"])
    ):
        raise ValueError("invalid qualified skill identity")
    return reference


def check_brief_fields(brief):
    """Reject invalid selections even in a file whose other fields are overridden."""
    if not isinstance(brief, dict):
        raise ValueError("briefs must be mappings")
    for key in brief:
        if not isinstance(key, str):
            raise ValueError("brief fields must be strings")
        if key.casefold() in {"workflow", "taskskill", "skill", "methods"} and key not in {
            "Skill",
            "methods",
        }:
            raise ValueError(f"unsupported brief field {key!r}, use Skill or methods")
    if "Skill" in brief:
        parse_method_reference(brief["Skill"], shorthand=True)
    if not isinstance(brief.get("ApplyEdits", False), bool):
        raise ValueError("ApplyEdits must be boolean")
    if "methods" in brief:
        if not isinstance(brief["methods"], list):
            raise ValueError("brief methods must be a list")
        for method in brief["methods"]:
            parse_method_reference(method)


def expand(value, bindings):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("path fields must be non-empty strings")
    for key, replacement in bindings.items():
        value = value.replace("${" + key + "}", str(replacement)).replace("{" + key + "}", str(replacement))
    if "{" in value or "}" in value:
        raise ValueError(f"unresolved path token: {value}")
    return value


def path_bindings(fields, repo_root, instruction_root):
    """Locate the assignment file and expand its fields against the same roots."""
    repo_root = Path(repo_root).resolve()
    instruction_root = Path(instruction_root).resolve()
    if not repo_root.is_dir() or not instruction_root.is_dir():
        raise ValueError("declared roots must exist")
    bindings = {"REPO_ROOT": repo_root, "INSTRUCTION_ROOT": instruction_root}
    explicit = fields.get("WorkingRoot", fields.get("WORKING_ROOT"))
    if explicit:
        working = (repo_root / expand(explicit, bindings)).resolve()
    else:
        anchor = fields.get("ScopePath", fields.get("DeliverablePath"))
        working = repo_root
        if isinstance(anchor, str) and "{WORKING_ROOT}" not in anchor:
            concrete = (repo_root / expand(anchor, bindings)).resolve()
            if concrete.is_relative_to(repo_root):
                parts = concrete.relative_to(repo_root).parts
                if len(parts) >= 2 and parts[0] in ("projects", "domains"):
                    working = repo_root / parts[0] / parts[1]
    if not working.is_relative_to(repo_root):
        raise ValueError("WORKING_ROOT outside active checkout")
    bindings["WORKING_ROOT"] = working
    return bindings


def normalize(inline, repo_root, instruction_root, file_values=None):
    """File fields fill omissions. Conflicting selections and authority fail."""
    check_brief_fields(inline)
    if file_values is not None:
        check_brief_fields(file_values)
        if file_values.get("ApplyEdits") is False and inline.get("ApplyEdits") is True:
            raise ValueError("inline brief contradicts file ApplyEdits denial")
        for field in ("Skill", "methods", "AllowedTools"):
            if field in inline and field in file_values and inline[field] != file_values[field]:
                raise ValueError(f"inline and file brief disagree on {field}")
    files = file_values or {}
    merged = {**files, **inline}
    bindings = path_bindings(merged, repo_root, instruction_root)
    working = bindings["WORKING_ROOT"]

    def path(value):
        return (bindings["REPO_ROOT"] / expand(value, bindings)).resolve()

    for key in PATH_FIELDS:
        if key in inline and key in files and path(inline[key]) != path(files[key]):
            raise ValueError(f"inline and file brief disagree on {key}")
        if key in merged:
            merged[key] = str(path(merged[key]))
    for left, right in [("InitTaskPath", "INIT_TASK_PATH"), ("WorkingRoot", "WORKING_ROOT")]:
        if left in merged and right in merged and merged[left] != merged[right]:
            raise ValueError(f"conflicting aliases: {left}/{right}")
    merged["ScopePath"] = merged.get("ScopePath", merged.get("DeliverablePath"))
    if not merged["ScopePath"]:
        raise ValueError("ScopePath is required")
    scope = Path(merged["ScopePath"])
    if not scope.exists():
        raise ValueError("ScopePath does not exist")
    if not scope.is_relative_to(working):
        raise ValueError("SCOPE_OUTSIDE_WORKTREE")
    for key in ("InitTaskPath", "INIT_TASK_PATH"):
        if key in merged and not Path(merged[key]).is_file():
            raise ValueError("InitTaskPath does not exist")
    if merged.get("TaskProfile") not in (None, "", "NONE", "DELIVERABLE_TASK"):
        raise ValueError("unsupported TaskProfile")
    if "AllowedWriteTargets" in inline and "AllowedWriteTargets" in files:
        if not isinstance(inline["AllowedWriteTargets"], list) or not isinstance(
            files["AllowedWriteTargets"], list
        ):
            raise ValueError("AllowedWriteTargets must be lists")
        if sorted(str(path(x)) for x in inline["AllowedWriteTargets"]) != sorted(
            str(path(x)) for x in files["AllowedWriteTargets"]
        ):
            raise ValueError("inline and file brief disagree on AllowedWriteTargets")
    targets = merged.get("AllowedWriteTargets", [])
    if not isinstance(targets, list):
        raise ValueError("AllowedWriteTargets must be a list")
    resolved = []
    for target in targets:
        value = path(target)
        # Resolve the static prefix too: an existing symlink before a glob cannot escape.
        if not value.is_relative_to(working):
            raise ValueError("WRITE_TARGET_OUTSIDE_WORKTREE")
        resolved.append(str(value))
    merged["AllowedWriteTargets"] = resolved if merged.get("ApplyEdits", False) else []
    merged["WorkingRoot"] = str(working)
    merged["InstructionRoot"] = str(bindings["INSTRUCTION_ROOT"])
    merged["write_authority"] = "explicit normalized targets, subject to host enforcement"
    return merged


def load_brief(inline, repo_root, instruction_root, *, sources=None):
    """Normalize structured INIT-TASK input and optionally retain both supplied mappings."""
    if find_spec("yaml") is None:
        raise ValueError("structured briefs require Python with PyYAML installed")
    check_brief_fields(inline)
    bindings = path_bindings(inline, repo_root, instruction_root)
    explicit = inline.get("InitTaskPath", inline.get("INIT_TASK_PATH"))
    candidate = None
    if explicit:
        candidate = (bindings["REPO_ROOT"] / expand(explicit, bindings)).resolve()
        if not candidate.is_file():
            raise ValueError("InitTaskPath does not exist")
    else:
        for key in ("ScopePath", "DeliverablePath"):
            if inline.get(key):
                trial = bindings["REPO_ROOT"] / expand(inline[key], bindings) / "INIT-TASK.md"
                if trial.is_file():
                    candidate = trial.resolve()
                    if not candidate.is_relative_to(bindings["WORKING_ROOT"]):
                        raise ValueError("implicit file brief outside working root")
                    break
    file_values = None
    if candidate:
        from tools.validation.method_eligibility import parse_yaml_mapping

        raw = candidate.read_text(encoding="utf-8")
        lines = raw.splitlines()
        if lines and lines[0] == "---" and "---" in lines[1:]:
            raw = "\n".join(lines[1 : lines.index("---", 1)])
        file_values = parse_yaml_mapping(raw, str(candidate))
    result = normalize(inline, repo_root, instruction_root, file_values)
    declared = result.get("InitTaskPath", result.get("INIT_TASK_PATH"))
    if declared and Path(declared) != candidate:
        raise ValueError("normalized InitTaskPath differs from the file read")
    result["file_brief"] = str(candidate) if candidate else None
    if sources is not None:
        sources.update(inline=inline, file=file_values)
    return result
