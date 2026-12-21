#!/usr/bin/env python3
"""Resolve role and skill inputs and report restrictions without running commands."""

from __future__ import annotations

import argparse
import fnmatch
import hashlib
import json
import posixpath
import re
import sys
from glob import escape
from pathlib import Path

if __name__ == "__main__":
    sys.dont_write_bytecode = True

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from tools.skill_runtime.normalize_brief import load_brief, parse_method_reference
from tools.validation.method_eligibility import (
    KNOWN_ROLES,
    contained,
    eligible_roles,
    parse_command,
    parse_json,
    resolve_tool,
)
from tools.validation.skill_package import (
    INDEX_SCHEMA,
    catalog_identity,
    frontmatter,
    package_digest,
    read_skill,
)


def fingerprint(path: Path, root: Path, content: bool = False) -> dict:
    raw = path.read_bytes()
    item = {
        "path": path.relative_to(root).as_posix(),
        "source_root": str(root),
        "sha256": hashlib.sha256(raw).hexdigest(),
    }
    if content:
        item["content"] = raw.decode("utf-8")
    return item


def normalize_method_selection(root: Path, skill=None, methods=()):
    """Bind selections to one catalog. Preserve the given order, repeats and spellings."""
    if not isinstance(methods, (list, tuple)):
        raise ValueError("methods must be an ordered list")
    ordered = [parse_method_reference(value) for value in methods]
    shorthand = parse_method_reference(skill, shorthand=True) if skill is not None else None
    selected = []
    if ordered or shorthand:
        _, library = catalog_identity(root)

        def qualify(reference):
            if "source" in reference and any(reference[key] != value for key, value in library.items()):
                raise ValueError("qualified skill identity is outside the declared catalog")
            return {**library, **reference}

        selected = [qualify(reference) for reference in ordered]
        if shorthand and (qualified := qualify(shorthand)) not in selected:
            ordered.append(shorthand)
            selected.append(qualified)
    return {
        "original_inputs": {"Skill": skill, "methods": list(methods)},
        "normalized_methods": ordered,
        "resolved_methods": selected,
    }


def command_constraints(layers, root, bindings):
    """Conjoin the command alternatives of each layer, including explicit denials."""
    groups = []
    resolved = []

    def bind(match):
        value = bindings.get(match[1])
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"unbound command expression: {match[0]}")
        # A concrete path containing a glob metacharacter must still mean that path.
        return escape(value)

    for layer in layers:
        if "commands" not in layer:
            continue
        group = []
        for expression in layer["commands"]:
            bound = re.sub(r"\{([A-Za-z_]\w*)\}", bind, expression)
            if "{" in bound or "}" in bound:
                raise ValueError(f"unbound command expression: {expression}")
            interpreter, tool, scope = parse_command(bound)
            group.append(bound)
            resolved.append(
                {
                    "expression": bound,
                    "interpreter": interpreter,
                    "tool": resolve_tool(root, tool),
                    "scope": scope,
                }
            )
        groups.append(group)
    constraints = {"all_of": groups}
    for item in resolved:
        prefix = item["expression"].rsplit(":", 1)[0].split()
        # A matching tool may still be denied for individual targets.
        matches = all(any(expr.rsplit(":", 1)[0].split() == prefix for expr in group) for group in groups)
        item["status"] = "check-targets" if matches else "denied"
    return constraints, resolved


def command_allowed(constraints, interpreter, tool, targets):
    """Every declared target must satisfy an alternative in every supplied layer."""
    targets = [posixpath.normpath(target) for target in targets]
    for alternatives in constraints["all_of"]:
        matches = []
        for expression in alternatives:
            prefix, scope = expression.rsplit(":", 1)
            if prefix.split() == [interpreter, tool]:
                matches.append(scope)
        if (
            not matches
            or not targets
            or not all(any(fnmatch.fnmatchcase(target, scope) for scope in matches) for target in targets)
        ):
            return False
    return True


def validate_policy(policy):
    if not isinstance(policy, dict) or set(policy) - {"host", "brief", "bindings"}:
        raise ValueError("policy must be an object with optional host, brief and bindings")
    bindings = policy.get("bindings", {})
    if not isinstance(bindings, dict) or any(not isinstance(v, str) for v in bindings.values()):
        raise ValueError("bindings must map names to strings")
    for layer in (policy.get("host", {}), policy.get("brief", {})):
        if not isinstance(layer, dict) or set(layer) - {"commands", "capabilities"}:
            raise ValueError("tool policy must be an object with optional commands and capabilities")
        if any(
            not isinstance(items, list) or any(not isinstance(item, str) for item in items)
            for items in layer.values()
        ):
            raise ValueError("tool restrictions must be lists of strings")


def load_role(root, role):
    path = contained(root, "agents/registry.json")
    registry = parse_json(path.read_text(encoding="utf-8"))
    if (
        not isinstance(registry, dict)
        or type(registry.get("schema_version")) is not int
        or registry["schema_version"] != 1
        or registry.get("skill_catalog")
        != {
            "schema": INDEX_SCHEMA,
            "catalog": "skills/catalog.yaml",
            "index": "skills/index.json",
        }
        or not isinstance(registry.get("roles"), dict)
        or role not in KNOWN_ROLES
        or role not in registry["roles"]
    ):
        raise ValueError("unsupported registry or unknown role")
    config = registry["roles"][role]
    if (
        not isinstance(config, dict)
        or not isinstance(config.get("tools"), list)
        or any(not isinstance(tool, str) for tool in config["tools"])
        or config.get("instruction") != f"agents/AGENT_{role}.md"
    ):
        raise ValueError("malformed role configuration")
    if role in ("TASK", "INTERLOCUTOR") and (
        type(config.get("type")) is not int
        or config.get("type") != 2
        or config.get("direct_entry") is not False
        or config.get("delegates_to") != []
        or config.get("allow_generalist_agent2") is not False
        or {"delegate_agent", "send_agent_update"}.intersection(config["tools"])
    ):
        raise ValueError("Type 2 roles cannot delegate")
    instruction = contained(root, config["instruction"])
    if instruction != root / config["instruction"]:
        raise ValueError("role instruction does not match the registered file")
    header = frontmatter(instruction)
    metadata = header.get("metadata", {})
    if (
        header["name"] != role.lower().replace("_", "-")
        or metadata.get("kind") != "instruction"
        or metadata.get("surface") != "role"
    ):
        raise ValueError(f"role instruction identity disagrees with registry: {role}")
    return path, registry["roles"], config, instruction


def resolve(
    root: Path, role: str, skill=None, resources=(), policy=None, methods=(), *, integrity_sha256=None
):
    """Resolve the role and policy ceilings. The CLI also binds assignment targets."""
    root = root.resolve()
    registry_path, roles, role_config, instruction = load_role(root, role)
    policy = {} if policy is None else policy
    validate_policy(policy)
    selection = normalize_method_selection(root, skill, methods)
    selected = selection.pop("resolved_methods")
    context = [fingerprint(instruction, root, True)]
    basis = [fingerprint(registry_path, root)]
    if selected:
        basis.append(fingerprint(contained(root, "skills/catalog.yaml"), root))
        if selected[0]["source"] == "bundled":
            basis.append(fingerprint(contained(root, "skills/integrity.json"), root))
    if resources and len(selected) != 1:
        raise ValueError("resources require exactly one selected skill")

    executions = []
    for reference in selected:
        name = reference["name"]
        package = read_skill(root, name, integrity_sha256=integrity_sha256)
        execution = package["execution"]
        if role not in eligible_roles(execution, roles):
            raise ValueError(f"skill {name} incompatible with role {role}")
        folder = root / "skills" / name
        for resource in dict.fromkeys(["SKILL.md", *resources]):
            if resource not in package["resources"]:
                raise ValueError(f"missing or escaping resource: {resource}")
            item = fingerprint(contained(folder, resource), root, True)
            if item["sha256"] != package["hashes"][resource]:
                raise ValueError(f"resource changed during selection: {resource}")
            context.append(item)
        companion = fingerprint(contained(folder, "execution.json"), root)
        if companion["sha256"] != package["hashes"]["execution.json"]:
            raise ValueError(f"execution.json changed during selection: {name}")
        basis.append(companion)
        executions.append(
            {
                "method": reference,
                "execution": execution,
                "hashes": package["hashes"],
                "package_sha256": package_digest(package),
            }
        )

    layers = [policy.get("host", {}), {"capabilities": role_config["tools"]}]
    layers.extend(item["execution"].get("tools", {}) for item in executions)
    layers.append(policy.get("brief", {}))
    capabilities = set.intersection(*(set(p["capabilities"]) for p in layers if "capabilities" in p))
    bindings = policy.get("bindings", {})
    commands, resolved_commands = command_constraints(layers, root, bindings)
    return {
        "schema_version": 1,
        "role": role,
        "skill": selected[0]["name"] if len(selected) == 1 else None,
        "methods": selected,
        "method_selection": selection,
        "role_configuration": role_config,
        "execution": executions[0]["execution"] if len(executions) == 1 else {},
        "method_executions": executions,
        "effective_tools": {"capabilities": sorted(capabilities), "commands": commands},
        "bindings": bindings,
        "resolved_commands": resolved_commands,
        "context": context,
        "configuration_basis": basis,
        "instruction_root": str(root),
        "tool_root": str(root / "tools"),
        "context_evidence": "Resolver inputs recorded. Host context delivery unverified.",
        "enforcement": "The host must enforce effective restrictions.",
    }


def bind_write_authority(result, brief):
    """Only an assignment with explicit targets can retain the write capability."""
    capabilities = result["effective_tools"]["capabilities"]
    targets = brief["AllowedWriteTargets"] if brief and "write" in capabilities else []
    if brief is not None:
        brief["AllowedWriteTargets"] = targets
    if not targets and "write" in capabilities:
        capabilities.remove("write")
    result["allowed_write_targets"] = targets


def apply_brief(brief, policy, repo_root, skill, methods):
    if "Skill" in brief:
        if skill is not None and skill != brief["Skill"]:
            raise ValueError("CLI and brief disagree on Skill")
        skill = brief["Skill"]
    if "methods" in brief:
        if methods and brief["methods"]:
            raise ValueError("methods supplied by both CLI and brief")
        methods = methods or brief["methods"]

    bindings = policy.setdefault("bindings", {})
    for key, value in {
        "scope_path": brief["ScopePath"],
        "WORKING_ROOT": brief["WorkingRoot"],
        "INSTRUCTION_ROOT": brief["InstructionRoot"],
        "REPO_ROOT": str(repo_root.resolve()),
    }.items():
        if bindings.setdefault(key, value) != value:
            raise ValueError(f"policy and brief disagree on binding: {key}")
    if "AllowedTools" in brief:
        commands = brief["AllowedTools"]
        if policy.setdefault("brief", {}).setdefault("commands", commands) != commands:
            raise ValueError("brief command policy has conflicting sources")
    return skill, methods


class Once(argparse.Action):
    """Prevent a later flag from discarding a role, policy, root or assignment."""

    def __call__(self, parser, namespace, value, option_string):
        if getattr(namespace, self.dest) is not None:
            parser.error(f"ambiguous {option_string}")
        setattr(namespace, self.dest, value)


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--root", type=Path, action=Once)
    parser.add_argument("--role", required=True, action=Once)
    parser.add_argument("--skill", action=Once, help="Skill name or sourceRootId:source:skill:name")
    parser.add_argument(
        "--method", action="append", default=[], help="Ordered JSON reference or qualified identity"
    )
    parser.add_argument("--brief", type=Path, action=Once, help="Structured inline brief JSON")
    parser.add_argument(
        "--repo-root", type=Path, action=Once, help="Active checkout root, required with --brief"
    )
    parser.add_argument("--resource", action="append", default=[], help="Package-relative text resource")
    parser.add_argument(
        "--policy", type=Path, action=Once, help="JSON host and brief restrictions and command bindings"
    )
    args = parser.parse_args()
    root = args.root or Path(__file__).resolve().parents[2]
    try:
        skill = args.skill
        methods = [parse_json(value) if value.lstrip().startswith("{") else value for value in args.method]
        policy = parse_json(args.policy.read_text(encoding="utf-8")) if args.policy else {}
        validate_policy(policy)
        brief = None
        brief_inputs = {}
        if args.brief:
            if not args.repo_root:
                raise ValueError("--brief requires --repo-root")
            inline = parse_json(args.brief.read_text(encoding="utf-8"))
            brief = load_brief(inline, args.repo_root, root, sources=brief_inputs)
            skill, methods = apply_brief(brief, policy, args.repo_root, skill, methods)
        result = resolve(root, args.role, skill, args.resource, policy, methods)
        bind_write_authority(result, brief)
        if brief:
            result["brief_inputs"] = brief_inputs
            result["brief"] = brief
        for path in (args.policy, args.brief, brief and brief["file_brief"]):
            if path:
                source = Path(path).resolve()
                result["configuration_basis"].append(fingerprint(source, source.parent))
        print(json.dumps(result, indent=2))
    except ModuleNotFoundError as exc:
        reason = "skill selection requires PyYAML" if exc.name == "yaml" else str(exc)
        parser.exit(2, f"ERROR: {reason}\n")
    except (ValueError, OSError, TypeError) as exc:
        parser.exit(2, f"ERROR: {exc}\n")


if __name__ == "__main__":
    main()
