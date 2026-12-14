#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from software_workflow_common import read_comparison_input


def flatten(value: Any, prefix: str = "$") -> dict[str, Any]:
    if isinstance(value, dict) and value:
        result: dict[str, Any] = {}
        for key in sorted(value):
            suffix = f".{key}" if key.isidentifier() else f"[{json.dumps(key)}]"
            result.update(flatten(value[key], prefix + suffix))
        return result
    if isinstance(value, list) and value:
        result = {}
        for index, item in enumerate(value):
            result.update(flatten(item, f"{prefix}[{index}]"))
        return result
    return {prefix: value}


def main() -> int:
    parser = argparse.ArgumentParser(description="Compare JSON API, schema, or migration artifacts.")
    parser.add_argument("before")
    parser.add_argument("after")
    args = parser.parse_args()
    try:
        before = flatten(read_comparison_input(Path(args.before)))
        after = flatten(read_comparison_input(Path(args.after)))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    report = {
        "schema": "chirality-structured-comparison/v1",
        "added": sorted(set(after) - set(before)),
        "removed": sorted(set(before) - set(after)),
        "changed": [
            {"path": key, "before": before[key], "after": after[key]}
            for key in sorted(set(before) & set(after))
            if before[key] != after[key] or isinstance(before[key], bool) != isinstance(after[key], bool)
        ],
    }
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
