#!/usr/bin/env python3
"""Compare selected v5 skills read-only, using each source's resolver inputs."""

import argparse
import hashlib
import json
import re
import sys
from itertools import combinations
from pathlib import Path

if __name__ == "__main__":
    sys.dont_write_bytecode = True  # The running Library can itself be one of the inputs.
if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from tools.skill_runtime.resolve_skill import Once, resolve, validate_policy
from tools.validation.method_eligibility import parse_json
from tools.validation.skill_package import NAME_RE, catalog_identity, package_digest, read_skill


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def file_state(path, sha256=None):
    if sha256 is None:
        with path.open("rb") as stream:
            sha256 = hashlib.file_digest(stream, "sha256").hexdigest()
    return sha256, path.stat().st_mode & 0o111


def inspect(root, name, policy, integrity_sha256):
    """Keep reportable evidence separate from binding values and instruction text."""
    source = {"name": name}
    try:
        root = root.resolve()
        _, library = catalog_identity(root)
    except (OSError, ValueError):
        source["error"] = "missing-or-invalid-catalog"
        return source, None
    source.update(library, kind="skill")
    identity = source.copy()
    if integrity_sha256:
        source["expected_integrity_sha256"] = integrity_sha256
    folder = root / "skills" / name
    try:
        package = read_skill(root, name, integrity_sha256=integrity_sha256)
    except (OSError, ValueError):
        if folder.is_symlink():
            source["error"] = "linked-package"
        elif not (folder / "SKILL.md").is_file():
            source["error"] = "missing-skill"
        elif not (folder / "execution.json").is_file():
            source["error"] = "missing-policy"
        elif integrity_sha256 or library["source"] == "bundled":
            source["error"] = "invalid-package-or-integrity"
        else:
            source["error"] = "invalid-or-incomplete-package"
        return source, None

    metadata = package["metadata"].get("metadata", {})
    source["ancestry_fields"] = [
        key for key in ("chirality-origin", "chirality-commit", "chirality-path", "chirality-release")
        if key in metadata
    ]
    source["eligible_roles"] = sorted(package["execution"]["compatible_roles"])
    files = {p: (package["hashes"][p], package["modes"][p]) for p in package["resources"]}
    source["package_sha256"] = package_digest(package)
    source["file_count"] = len(files)
    facts = {"files": files, "dependencies": {}, "role_limits": {}, "capabilities": {}, "commands": {}, "targets": {}}
    basis = {}
    for role in source["eligible_roles"]:
        try:
            result = resolve(root, role, skill=name, policy=policy, integrity_sha256=integrity_sha256)
            if (result["methods"] != [identity]
                    or result["method_executions"][0]["hashes"] != package["hashes"]):
                raise ValueError("source changed during resolution")
            instruction = result["context"][0]
            path = instruction["path"]
            dependencies = {path: file_state(root / path, instruction["sha256"])}
            for command in result["resolved_commands"]:
                tool = Path(command["tool"])
                dependencies[tool.relative_to(root).as_posix()] = file_state(tool)
        except (OSError, ValueError):
            source.setdefault("unresolved_roles", []).append(role)
            continue
        facts["dependencies"].update(dependencies)
        facts["role_limits"][role] = {
            key: result["role_configuration"].get(key)
            for key in ("type", "direct_entry", "delegates_to", "allow_generalist_agent2", "write_scope")
        }
        facts["capabilities"][role] = result["effective_tools"]["capabilities"]
        facts["commands"][role] = result["effective_tools"]["commands"]
        facts["targets"][role] = [cmd["scope"] for cmd in result["resolved_commands"]]
        basis[role] = {item["path"]: item["sha256"] for item in result["configuration_basis"]}
    source["dependency_count"] = len(facts["dependencies"])
    if basis:
        source["resolution_sha256"] = digest([basis, facts])
    return source, facts


def differences(left, right, unresolved):
    """Compare roles only where both resolutions succeeded. Origins are separate evidence."""
    changed = {}
    for subject in left:
        a, b = left[subject], right[subject]
        common = a.keys() & b.keys()
        if subject in ("files", "dependencies"):
            names = {path for path in common if a[path][0] != b[path][0]}
            if subject == "files" or not unresolved:
                names.update(a.keys() ^ b.keys())
            modes = sorted(path for path in common if a[path][1] != b[path][1])
            if modes:
                changed["file_modes" if subject == "files" else "dependency_modes"] = modes
        else:
            names = {role for role in common if a[role] != b[role]}
        if names:
            changed[subject] = sorted(names)
    return changed


def compare(roots, names, policy):
    sources, facts, pairs = {}, {}, {}
    for label, (root, expected) in roots.items():
        sources[label], facts[label] = inspect(root, names[label], policy, expected)
    for a, b in combinations(roots, 2):
        if facts[a] is None or facts[b] is None:
            continue
        unresolved = any("unresolved_roles" in sources[key] for key in (a, b))
        changes = differences(facts[a], facts[b], unresolved)
        if sources[a]["eligible_roles"] != sources[b]["eligible_roles"]:
            changes["eligibility"] = True
        pairs[f"{a}_to_{b}"] = changes
    complete = all("error" not in s and "unresolved_roles" not in s for s in sources.values())
    if complete:
        status = "different" if any(pairs.values()) else "equal"
    else:
        status = "partial" if pairs else "failed"
    return {
        "status": status,
        "history": "caller-supplied" if facts.get("prior") and pairs else "unavailable",
        "sources": sources,
        "differences": pairs,
    }


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, allow_abbrev=False,
        epilog="Use python3 -B -m to suppress Python's module cache. Print JSON to stdout. "
               "Exit 0 for equal, 1 for different, 2 for empty, failed, partial or invalid invocation. "
               "Check catalogs, files, roles, tools, bindings and integrity on failure. "
               "Keep names, relative paths and digests private. No commands run or adoption records change.",
    )
    for label in ("prior", "local", "proposed"):
        parser.add_argument(f"--{label}", type=Path, metavar="ROOT", action=Once,
                            required=label != "prior", help=f"{label} root containing skills and agents")
    for label in ("prior", "proposed"):
        parser.add_argument(f"--{label}-integrity", action=Once, metavar="SHA256",
                            help=f"independently verified digest of the bundled {label} skills/integrity.json "
                                 "(default uses the running Library, never trust the copy under inspection)")
    parser.add_argument("--skill", action="append", default=[], metavar="NAME",
                        help="select this name in each root (repeatable, no selection compares nothing)")
    parser.add_argument("--map", action="append", nargs="+", default=[], metavar="NAME",
                        help="map LOCAL PROPOSED [PRIOR] names (repeatable, PRIOR defaults to PROPOSED)")
    parser.add_argument("--policy", type=Path, action=Once, metavar="FILE",
                        help="same resolver policy JSON for all roles and roots")
    args = parser.parse_args()
    roots = {}
    for label in ("prior", "local", "proposed"):
        root = getattr(args, label)
        expected = getattr(args, f"{label}_integrity", None)
        if expected is not None and (not root or not re.fullmatch("[0-9a-fA-F]{64}", expected)):
            parser.error(f"--{label}-integrity requires --{label} and 64 hexadecimal digits")
        if root:
            roots[label] = root, expected and expected.lower()
    selections = {}
    for names in [[name, name] for name in args.skill] + args.map:
        if len(names) not in (2, 3) or (len(names) == 3 and not args.prior):
            parser.error("use --map LOCAL PROPOSED, adding a third name only with --prior")
        if not all(NAME_RE.fullmatch(name) for name in names):
            parser.error("invalid skill name")
        local, proposed = names[:2]
        selections.setdefault(local, set()).add((proposed, names[-1]))
    try:
        policy = parse_json(args.policy.read_text(encoding="utf-8")) if args.policy else {}
        validate_policy(policy)
    except (OSError, ValueError):
        parser.error("unreadable or invalid resolver policy JSON")

    results = []
    for local, choices in selections.items():
        if len(choices) != 1:
            candidates = [{"proposed": p, "prior": h} if args.prior else {"proposed": p}
                          for p, h in sorted(choices)]
            results.append({"status": "failed", "local": local, "error": "ambiguous-mapping",
                            "candidates": candidates})
            continue
        proposed, prior = next(iter(choices))
        results.append(compare(roots, {"local": local, "proposed": proposed, "prior": prior}, policy))
    complete = sum(r["status"] in ("equal", "different") for r in results)
    pairs = sum(len(r.get("differences", {})) for r in results)
    if not results:
        status = "empty"
    elif complete != len(results):
        status = "partial" if pairs else "failed"
    else:
        status = "different" if any(r["status"] == "different" for r in results) else "equal"
    print(json.dumps({
        "schema": "chirality-skill-comparison/v1",
        "status": status,
        "coverage": {"requested": len(results), "complete": complete, "pairs_compared": pairs},
        "policy_sha256": digest(policy),
        "comparisons": results,
        "limits": [
            "Mappings and any prior source come from the caller. Ancestry, intent and publication are unverified.",
            "Without a prior source, differences have no historical attribution.",
            "Compares package files, role instructions, direct command tools and resolver ceilings for eligible roles.",
            "Prose-only prerequisites, transitive dependencies, assignment, host delivery and enforcement are unverified.",
        ],
    }, indent=2))
    return {"equal": 0, "different": 1}.get(status, 2)


if __name__ == "__main__":
    sys.exit(main())
