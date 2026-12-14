#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from software_workflow_common import contained_path, read_comparison_input, sha256


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify generated files against recorded SHA-256 digests.")
    parser.add_argument("root")
    parser.add_argument("manifest")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    findings = []
    try:
        manifest = read_comparison_input(Path(args.manifest))
        files = manifest.get("files") if isinstance(manifest, dict) else None
        if not isinstance(files, dict) or not files:
            parser.error("expected a nonempty files mapping, no files verified")
        if not root.is_dir():
            parser.error("expected an existing root directory")
        for relative, expected in sorted(files.items()):
            if not relative or Path(relative).is_absolute() or ".." in Path(relative).parts:
                parser.error(f"expected a relative file path under the root: {relative!r}")
            if not isinstance(expected, str) or not re.fullmatch(r"[a-fA-F0-9]{64}", expected):
                parser.error(f"expected a SHA-256 digest for {relative!r}")
            path = contained_path(root, relative)
            actual = sha256(path) if path.is_file() else None
            if actual != expected.lower():
                findings.append({"path": relative, "expected": expected, "actual": actual})
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    report = {
        "schema": "chirality-generated-drift/v1",
        "status": "PASS" if not findings else "FAIL",
        "findings": findings,
    }
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if not findings else 1


if __name__ == "__main__":
    raise SystemExit(main())
