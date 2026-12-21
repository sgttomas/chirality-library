"""One package decision for validation, discovery and direct selection.

The trusted tools and integrity file belong to the same reviewed Library
revision. Neither an incoming package nor its discovery index supplies trust.
"""
from __future__ import annotations

import hashlib
import json
import re
import stat
from pathlib import Path

from tools.validation.method_eligibility import (
    SOURCE_ROOT_ID, SOURCES, parse_command, parse_json, parse_yaml_mapping,
    read_execution, resolve_tool,
)

NAME_RE = re.compile(r"(?=.{1,64}\Z)[a-z0-9]+(?:-[a-z0-9]+)*")
CATALOG_SCHEMA = "chirality-skill-catalog/v1"
INDEX_SCHEMA = "chirality-skill-index/v1"
INTEGRITY_SCHEMA = "chirality-skill-integrity/v1"
LIBRARY = {"source": "bundled", "sourceRootId": "chirality-library"}
TRUST_ROOT = Path(__file__).resolve().parents[2]


def frontmatter(path: Path) -> dict:
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        raise ValueError(f"{path}: expected complete YAML frontmatter")
    end = lines.index("---", 1)
    if not any(line.strip() for line in lines[end+1:]):
        raise ValueError(f"{path}: empty instruction body")
    fields = parse_yaml_mapping("\n".join(lines[1:end]), str(path))
    for field in ("name", "description"):
        value = fields.get(field)
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{path}: frontmatter requires a non-empty {field}")
    if "metadata" in fields and not isinstance(fields["metadata"], dict):
        raise ValueError(f"{path}: frontmatter metadata must be a mapping")
    return fields


def _directory(root: Path) -> Path:
    folder = root / "skills"
    if folder.is_symlink() or not folder.is_dir():
        raise ValueError("expected an ordinary skills directory")
    return folder


def _regular(path: Path) -> Path:
    if path.is_symlink() or not path.is_file():
        raise ValueError(f"missing or escaping resource: {path.name}")
    return path


def catalog_identity(root: Path) -> tuple[Path, dict]:
    path = _regular(_directory(root) / "catalog.yaml")
    catalog = parse_json(path.read_text(encoding="utf-8"))
    if not isinstance(catalog, dict) or catalog.get("schema") != CATALOG_SCHEMA:
        raise ValueError("unsupported skill catalog")
    library = catalog.get("library")
    if (not isinstance(library, dict) or set(library) != {"source", "sourceRootId"}
            or library["source"] not in SOURCES or not isinstance(library["sourceRootId"], str)
            or not SOURCE_ROOT_ID.fullmatch(library["sourceRootId"])):
        raise ValueError("invalid skill catalog identity")
    if library["source"] == "bundled" or library["sourceRootId"] == LIBRARY["sourceRootId"]:
        if library != LIBRARY:
            raise ValueError("reserved bundled skill identity")
    elif set(catalog) != {"schema", "library"} or (path.parent / "integrity.json").exists():
        raise ValueError("local skill catalog must contain only schema and library")
    return path, library


def _skill_header(path: Path, name: str, bundled: bool) -> dict:
    data = frontmatter(path)
    if data["name"] != name:
        raise ValueError(f"skill name must match folder: {name}")
    if "allowed-tools" in data:
        raise ValueError(f"{name}: allowed-tools would pre-approve tools")
    if set(data) - {"name", "description", "metadata", "license", "compatibility"}:
        raise ValueError(f"{name}: unsupported skill frontmatter key")
    if len(data["description"]) > 1024:
        raise ValueError(f"{name}: description exceeds 1024 characters")
    for key in ("license", "compatibility"):
        if key in data and (not isinstance(data[key], str) or not data[key].strip()):
            raise ValueError(f"{name}: expected non-empty {key} string")
    if len(data.get("compatibility", "")) > 500:
        raise ValueError(f"{name}: compatibility exceeds 500 characters")
    meta = data.get("metadata", {})
    if any(not isinstance(k, str) or not isinstance(v, str) for k, v in meta.items()):
        raise ValueError(f"{name}: skill metadata must map strings to strings")
    if set(meta) & {"status", "date", "revision", "upstream"}:
        raise ValueError(f"{name}: unsupported skill metadata field")
    for field, expected in (("kind", "instruction"), ("surface", "skill")):
        if (bundled or field in meta) and meta.get(field) != expected:
            raise ValueError(f"{name}: expected metadata.{field} {expected}")
    return data


def package_names(root: Path) -> list[str]:
    names = []
    for p in _directory(root).iterdir():
        if p.is_symlink():
            raise ValueError(f"link in skills directory: {p.name}")
        if p.is_dir() and not p.name.startswith("."):
            if not NAME_RE.fullmatch(p.name):
                raise ValueError(f"invalid skill name: {p.name}")
            names.append(p.name)
    return sorted(names)


def inspect_skill(root: Path, name: str, *, bundled: bool) -> dict:
    """Inspect source for authorship. This alone never establishes a bundled identity."""
    if not isinstance(name, str) or not NAME_RE.fullmatch(name):
        raise ValueError("invalid skill name")
    folder = _directory(root) / name
    if folder.is_symlink() or not folder.is_dir():
        raise ValueError(f"unknown skill {name} (missing or escaping resource)")
    hashes, modes = {}, {}
    for path in sorted(folder.rglob("*")):
        rel = path.relative_to(folder)
        if path.is_symlink():
            raise ValueError(f"{name}: linked resource {rel}")
        if path.is_dir():
            continue
        info = path.stat()
        if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
            raise ValueError(f"{name}: expected ordinary unlinked file {rel}")
        if bundled and path.suffix.lower() == ".pyc":
            raise ValueError(f"{name}: Python bytecode is outside the bundled source set: {rel}")
        if rel.as_posix() == "WORKFLOW.md":
            raise ValueError(f"{name}: unexpected WORKFLOW.md in skill")
        hashes[rel.as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
        modes[rel.as_posix()] = 0o755 if info.st_mode & stat.S_IXUSR else 0o644
    data = _skill_header(_regular(folder / "SKILL.md"), name, bundled)
    execution = read_execution(folder)
    for command in execution.get("tools", {}).get("commands", []):
        _, tool, _ = parse_command(command)
        resolve_tool(root, tool)
    return {"metadata": data, "execution": execution, "resources": sorted(hashes),
            "hashes": hashes, "modes": modes}


def package_digest(skill: dict) -> str:
    members = [(p, skill["modes"][p], skill["hashes"][p]) for p in skill["resources"]]
    return hashlib.sha256(json.dumps(members, ensure_ascii=True).encode("ascii")).hexdigest()


def trusted_packages(root: Path, *, integrity_sha256: str | None = None) -> dict:
    path = _regular(_directory(root) / "integrity.json")
    raw = path.read_bytes()
    if integrity_sha256 is None:
        trusted = _regular(_directory(TRUST_ROOT) / "integrity.json")
        integrity_sha256 = hashlib.sha256(trusted.read_bytes()).hexdigest()
    if hashlib.sha256(raw).hexdigest() != integrity_sha256:
        raise ValueError("bundled integrity reference differs from the selected Library")
    doc = parse_json(raw.decode("utf-8"))
    if (not isinstance(doc, dict) or doc.get("schema") != INTEGRITY_SCHEMA
            or not isinstance(doc.get("packages"), dict) or not doc["packages"]):
        raise ValueError("invalid skill integrity reference")
    return doc["packages"]


def read_skill(root: Path, name: str, *, integrity_sha256: str | None = None) -> dict:
    """Select only a complete package at its declared origin, with or without an index."""
    _, identity = catalog_identity(root)
    bundled = identity == LIBRARY
    if integrity_sha256 is not None and not bundled:
        raise ValueError("a bundled integrity reference requires a bundled origin")
    skill = inspect_skill(root, name, bundled=bundled)
    if bundled and trusted_packages(root, integrity_sha256=integrity_sha256).get(name) != package_digest(skill):
        raise ValueError(f"{name}: package differs from the selected Library integrity reference")
    return skill
