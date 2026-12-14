"""Execution policy shared by package authors and the single-root resolver."""

import json
import re
from pathlib import Path

KNOWN_ROLES = ("HELP_HUMAN", "HELPS_HUMANS", "WORKING_ITEMS", "TASK", "INTERLOCUTOR")
SOURCE_ROOT_ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,127}")
SOURCES = ("project", "user", "bundled")


def _unique_mapping(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate key: {key}")
        result[key] = value
    return result


def parse_json(raw: str):
    return json.loads(raw, object_pairs_hook=_unique_mapping)


def parse_yaml_mapping(raw: str, label: str) -> dict:
    """Reject duplicate keys in package headers and file briefs, including nested policies."""
    import yaml

    class UniqueKeyLoader(yaml.SafeLoader):
        def construct_mapping(self, node, deep=False):
            pairs = self.construct_pairs(node, deep=deep)
            return _unique_mapping(pairs)

    try:
        value = yaml.load(raw, Loader=UniqueKeyLoader)
    except (TypeError, ValueError, yaml.YAMLError) as exc:
        raise ValueError(f"{label}: {exc}") from exc
    if not isinstance(value, dict):
        raise ValueError(f"{label}: YAML metadata must be a mapping")
    return value


def contained(root: Path, relative: str) -> Path:
    if not isinstance(relative, str) or not relative or Path(relative).is_absolute():
        raise ValueError(f"invalid resource path: {relative!r}")
    path = (root / relative).resolve()
    if not path.is_relative_to(root.resolve()) or not path.is_file():
        raise ValueError(f"missing or escaping resource: {relative}")
    return path


def resolve_tool(root: Path, tool: str) -> str:
    if not tool.startswith("tools/"):
        raise ValueError("repository commands must name tools/ paths")
    allowed = (root / "tools").resolve()
    resolved = contained(root, tool)
    if not allowed.is_relative_to(root.resolve()) or not resolved.is_relative_to(allowed):
        raise ValueError("command path escapes declared tools directory")
    return str(resolved)


def parse_command(expression: str) -> tuple[str, str, str]:
    prefix, _, scope = expression.rpartition(":")
    parts = prefix.split()
    if len(parts) != 2 or not scope.strip():
        raise ValueError(f"invalid command expression: {expression}")
    return parts[0], parts[1], scope


def read_execution(package: Path, *, legacy_resolution: bool = False) -> dict | None:
    """Authoring requires compatible_roles. Only resolution accepts an omitted field."""
    path = package / "execution.json"
    if not path.exists() and not path.is_symlink():
        return None
    value = parse_json(contained(package, "execution.json").read_text(encoding="utf-8"))
    if (not isinstance(value, dict) or type(value.get("schema_version")) is not int
            or value["schema_version"] != 1 or set(value) - {"schema_version", "compatible_roles", "tools"}):
        raise ValueError(f"malformed execution.json: {package.name}")
    if "compatible_roles" not in value:
        if not legacy_resolution:
            raise ValueError(f"malformed execution.json: missing compatible_roles in {package.name}")
    else:
        roles = value["compatible_roles"]
        if (not isinstance(roles, list) or any(role not in KNOWN_ROLES for role in roles)
                or len(roles) != len(set(roles))):
            raise ValueError(f"malformed execution.json for {package.name}: malformed compatible_roles")
    tools = value.get("tools", {})
    if not isinstance(tools, dict) or set(tools) - {"capabilities", "commands"}:
        raise ValueError(f"malformed execution tools: {package.name}")
    if any(not isinstance(items, list) or any(not isinstance(item, str) for item in items)
           for items in tools.values()):
        raise ValueError(f"malformed execution tool lists: {package.name}")
    return value


def eligible_roles(execution: dict | None, registered_roles=KNOWN_ROLES) -> list[str]:
    """Legacy custom registries also inherit. INTERLOCUTOR always needs an explicit opt-in."""
    if execution is not None and "compatible_roles" in execution:
        return execution["compatible_roles"]
    return [role for role in registered_roles if role != "INTERLOCUTOR"]


LEGACY_DEFAULT_ROLES = tuple(eligible_roles(None))
