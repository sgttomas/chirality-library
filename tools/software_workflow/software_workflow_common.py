from __future__ import annotations

import hashlib
import json
import math
from fnmatch import fnmatchcase
from pathlib import Path
from typing import Any


SCHEMA = "chirality-software-workflow/v1"


def read_comparison_input(path: Path) -> Any:
    def unique_object(pairs):
        obj = {}
        for key, value in pairs:
            if key in obj:
                raise ValueError(f"duplicate key in {path}: {key!r}")
            obj[key] = value
        return obj

    def invalid_number(value):
        raise ValueError(f"invalid JSON number in {path}: {value}")

    def finite_number(value):
        number = float(value)
        if not math.isfinite(number):
            invalid_number(value)
        return number

    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_object,
                      parse_float=finite_number, parse_constant=invalid_number)


def load_profile(path: Path) -> tuple[Path, dict[str, Any]]:
    profile_path = path.resolve()
    data = json.loads(profile_path.read_text(encoding="utf-8"))
    if data.get("schema") != SCHEMA:
        raise ValueError(f"unsupported profile schema: {data.get('schema')!r}")
    project_root = (profile_path.parent / data.get("project_root", ".")).resolve()
    if not project_root.is_dir():
        raise ValueError(f"project_root does not exist: {project_root}")
    return project_root, data


def contained_path(root: Path, relative: str) -> Path:
    candidate = (root / relative).resolve()
    candidate.relative_to(root.resolve())
    return candidate


def matches(path: str, patterns: list[str]) -> bool:
    return any(fnmatchcase(path, pattern) for pattern in patterns)


def matches_rule(path: str, rule: dict) -> bool:
    return matches(path, rule.get("paths", [])) and not matches(path, rule.get("exclude_paths", []))


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()
