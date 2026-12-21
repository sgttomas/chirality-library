#!/usr/bin/env python3
"""Check a v5 skill collection, its execution conditions and its generated index."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from tools.validation.build_skill_index import check_index, validate_and_build
from tools.validation.skill_package import TRUST_ROOT, package_names, read_skill


def validate_skill_dir(skill_dir: Path, repo_root: Path) -> dict:
    issues = []
    try:
        if skill_dir.absolute() != (repo_root / "skills" / skill_dir.name).absolute():
            raise ValueError("skill outside the selected collection")
        read_skill(repo_root, skill_dir.name)
    except (ValueError, OSError) as exc:
        issues.append(str(exc))
    return {"skill": skill_dir.name, "valid": not issues, "issues": issues}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=TRUST_ROOT, help="root containing skills/")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    root = args.root.resolve()
    issues, results = [], []
    try:
        names = package_names(root)
        results = [validate_skill_dir(root / "skills" / name, root) for name in names]
        if all(item["valid"] for item in results):
            check_index(root, validate_and_build(root))
    except (ValueError, OSError) as exc:
        issues.append(str(exc))
    invalid = sum(not r["valid"] for r in results)
    report = {"checked_skill_count": len(results), "invalid_skill_count": invalid,
              "issues": issues, "results": results}
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        for item in results:
            print("PASS" if item["valid"] else "FAIL", item["skill"], *item["issues"])
        for issue in issues:
            print("FAIL", issue, file=sys.stderr)
    return int(bool(invalid or issues or not results))


if __name__ == "__main__":
    raise SystemExit(main())
