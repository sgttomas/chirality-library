#!/usr/bin/env python3
"""Derive the skill index from complete packages at one declared origin."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import sys
from tempfile import NamedTemporaryFile

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from tools.validation.method_eligibility import SOURCES, parse_json
from tools.validation.skill_package import (
    INDEX_SCHEMA, INTEGRITY_SCHEMA, LIBRARY, NAME_RE, TRUST_ROOT,
    catalog_identity, inspect_skill, package_digest, package_names, read_skill, trusted_packages,
)

CENTRAL = (
    "create-skill",
    "project-setup",
    "project-decomp",
    "software-decomp",
    "scope-change",
)
# Ordered core navigation set: the central skills, with software-prd ahead
# of software-decomp (core in navigation but not central), and the
# reconciliation skill the App shows at first glance.
CORE = (
    "create-skill",
    "project-setup",
    "project-decomp",
    "software-prd",
    "software-decomp",
    "scope-change",
    "reconciliation",
)
CORE_DISPLAY_NAMES = {
    "reconciliation": "Reconcile a whole undertaking",
}
NAVIGATION_CATEGORIES = ("core", "specialist")
NAVIGATION_TIERS = ("primary", "supporting")


def _navigation_name(value: object, where: str) -> str:
    if not isinstance(value, str) or not NAME_RE.fullmatch(value):
        raise ValueError(f"navigation {where}: invalid skill name {value!r}")
    return value


def parse_navigation(navigation: object) -> dict[str, dict]:
    """Validate the catalog navigation partition and return per-skill descriptors.

    Every bundled skill must appear exactly once across the core and
    specialist groups. The caller compares the returned names against the
    discovered packages so missing and extra names are reported precisely.
    """
    if not isinstance(navigation, dict) or set(navigation) != set(NAVIGATION_CATEGORIES):
        raise ValueError("navigation must contain exactly core and specialist")
    core, specialist = (navigation[key] for key in NAVIGATION_CATEGORIES)
    if not isinstance(core, list) or not isinstance(specialist, list):
        raise ValueError("navigation categories must be lists")
    placements: dict[str, dict] = {}

    def place(name: str, descriptor: dict) -> None:
        if name in placements:
            raise ValueError(f"navigation places skill more than once: {name}")
        placements[name] = descriptor

    core_names = []
    for order, item in enumerate(core):
        if not isinstance(item, dict) or not {"name"} <= set(item) <= {"name", "displayName"}:
            raise ValueError("navigation core entries must contain name and optional displayName only")
        name = _navigation_name(item.get("name"), "core")
        core_names.append(name)
        expected_display = CORE_DISPLAY_NAMES.get(name)
        if item.get("displayName") != expected_display or ("displayName" in item and expected_display is None):
            raise ValueError(f"navigation core displayName for {name} must be {expected_display!r}")
        descriptor = {"category": "core", "tier": "primary", "order": order}
        if expected_display is not None:
            descriptor["displayName"] = expected_display
        place(name, descriptor)
    if tuple(core_names) != CORE:
        raise ValueError(f"navigation core must be exactly {list(CORE)} in order; got {core_names}")

    group_keys = set()
    for group_order, group in enumerate(specialist):
        if not isinstance(group, dict) or set(group) != {"key", "label", "skills"}:
            raise ValueError("navigation specialist groups must contain key, label and skills only")
        key = _navigation_name(group.get("key"), "specialist group key")
        if key in group_keys:
            raise ValueError(f"navigation specialist group key is not unique: {key}")
        group_keys.add(key)
        label = group.get("label")
        if not isinstance(label, str) or not label.strip():
            raise ValueError(f"navigation specialist group {key} requires a non-empty label")
        skills = group.get("skills")
        if not isinstance(skills, list) or not skills:
            raise ValueError(f"navigation specialist group {key} requires a non-empty skill list")
        for order, item in enumerate(skills):
            if not isinstance(item, dict) or not {"name"} <= set(item) <= {"name", "tier"}:
                raise ValueError(f"navigation specialist group {key} entries must contain name and optional tier only")
            name = _navigation_name(item.get("name"), f"specialist group {key}")
            tier = item.get("tier", "primary")
            if tier not in NAVIGATION_TIERS:
                raise ValueError(f"navigation tier for {name} must be one of {list(NAVIGATION_TIERS)}")
            place(name, {
                "category": "specialist", "tier": tier, "order": order,
                "group": {"key": key, "label": label, "order": group_order},
            })

    return placements


def _inventory(root: Path) -> tuple[dict, list[str], dict]:
    path, library = catalog_identity(root)
    names = package_names(root)
    if not names:
        raise ValueError("no skill packages")
    if library != LIBRARY:
        return library, names, {}
    catalog = parse_json(path.read_text(encoding="utf-8"))
    if set(catalog) != {"schema", "library", "centralSkillNames", "navigation"}:
        raise ValueError("expected a skill catalog with centralSkillNames and navigation")
    if catalog["centralSkillNames"] != list(CENTRAL):
        raise ValueError("centralSkillNames must equal the ordered central skills")
    navigation = parse_navigation(catalog["navigation"])
    if set(navigation) != set(names):
        raise ValueError(
            "navigation/package disagreement: "
            f"missing={sorted(set(names) - set(navigation))}, extra={sorted(set(navigation) - set(names))}"
        )
    return library, names, navigation


def integrity_reference(root: Path) -> dict:
    """For an explicit source edit only. Never update trust as part of discovery."""
    library, names, _ = _inventory(root)
    if library != LIBRARY or root.resolve() != TRUST_ROOT:
        raise ValueError("only the Library authoring tree can produce its integrity reference")
    return {
        "schema": INTEGRITY_SCHEMA,
        "packages": {name: package_digest(inspect_skill(root, name, bundled=True)) for name in names},
    }


def validate_and_build(root: Path) -> dict:
    root = root.resolve()
    library, names, navigation = _inventory(root)
    if library == LIBRARY and set(trusted_packages(root)) != set(names):
        raise ValueError("the skill inventory differs from the integrity reference")
    methods = []
    for name in names:
        package = read_skill(root, name)
        execution = package["execution"]
        fields = package["metadata"]
        item = {
            **library, "kind": "skill", "name": name,
            "path": f"skills/{name}/SKILL.md",
            "description": fields["description"],
            "metadata": fields.get("metadata", {}),
            "central": bool(navigation) and name in CENTRAL,
            "executionRoleIds": execution["compatible_roles"],
            "execution": execution,
            "resources": package["resources"],
            "packageSha256": package_digest(package),
        }
        if name in navigation:
            item["navigation"] = navigation[name]
        methods.append(item)
    return {
        "schema": INDEX_SCHEMA,
        "library": library,
        "precedence": list(SOURCES),
        "centralSkillNames": list(CENTRAL) if navigation else [],
        "methods": methods,
        "discoveryContract": {
            "packageMetadata": "skills/<name>/SKILL.md#yaml-frontmatter",
            "executionCompanion": "execution.json",
            "flatProjectMarkdown": "document-only",
            "malformedHigherPrecedence": "block-identity",
            "collisionHandling": "expose-all-qualified-candidates",
            "resourceContainment": "ordinary-package-files-only",
        },
    }


def encoded(data: dict) -> bytes:
    return (json.dumps(data, indent=2, ensure_ascii=False) + "\n").encode("utf-8")


def check_index(root: Path, data: dict) -> None:
    target = root / "skills/index.json"
    if target.is_symlink() or not target.is_file() or target.read_bytes() != encoded(data):
        raise ValueError("skills/index.json is missing or stale")


def _write(path: Path, data: dict) -> None:
    if path.is_symlink() or (path.exists() and not path.is_file()):
        raise ValueError(f"refusing non-regular output: {path.name}")
    with NamedTemporaryFile(dir=path.parent, delete=False) as f:
        tmp = Path(f.name)
        try:
            f.write(encoded(data))
            f.close()
            tmp.chmod(0o644)
            os.replace(tmp, path)
        finally:
            tmp.unlink(missing_ok=True)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--root", type=Path, default=TRUST_ROOT, help="root containing skills/")
    parser.add_argument("--loader-root", type=Path, action="append", default=[],
                        help="refuse overlap with this known executable workflow directory (repeatable)")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="validate the index without writing")
    mode.add_argument("--refresh-integrity", action="store_true",
                      help="propose new bundled package digests from reviewed sources, without indexing")
    args = parser.parse_args()
    root = args.root.resolve()
    try:
        collection = (root / "skills").resolve()
        for directory in args.loader_root:
            loader = directory.resolve()
            if collection.is_relative_to(loader) or loader.is_relative_to(collection):
                raise ValueError("skill collection overlaps a workflow loader root")
        if args.refresh_integrity:
            reference = integrity_reference(root)
            _write(root / "skills/integrity.json", reference)
            print(json.dumps({"packages": len(reference["packages"]), "output": "skills/integrity.json"}))
            return 0
        data = validate_and_build(root)
        if args.check:
            check_index(root, data)
        else:
            _write(root / "skills/index.json", data)
        print(json.dumps({"status": "PASS", "methods": len(data["methods"]), "index": "skills/index.json"}))
        return 0
    except (OSError, ValueError) as error:
        parser.exit(1, f"Invalid skill catalog: {error}\n")


if __name__ == "__main__":
    raise SystemExit(main())
