#!/usr/bin/env python3
"""Validate candidate ScopeOfWork.md documents and resolve deliverable format."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

from common import SowError, load_catalog, parse_sow, resolve_production_format
from derive_review_checklist import definition_records

# The kinds a verification entry states, as scope-of-work's "Verification
# entries" names them. An entry that combines kinds opens with one of them.
# References to the entry's own criteria may come before the kind
# ("AC-001, executable check (...)").
VERIFICATION_KINDS = ("Executable check", "Comparison with a named reference", "Judgment by")
KIND_RE = re.compile(
    r"(?:[`*_]*[A-Z]+-\d+[`*_]*\s*(?:,|;|:|and\b|&|\u2014|\u2013|-)?\s*)*"
    r"[`*_]*(?:" + "|".join(re.escape(kind) for kind in VERIFICATION_KINDS) + r")\b",
    re.IGNORECASE,
)


def verification_kind_report(sow_path: Path) -> tuple[dict[str, object], list[str]]:
    """Which VER definitions open their one-line definition by stating a kind."""
    doc = parse_sow(sow_path)
    ver_ids = list(dict.fromkeys(item for item in doc.definitions if item.startswith("VER-")))
    records = definition_records(doc, ("VER",), load_catalog().width)
    missing = [
        ver_id for ver_id in ver_ids
        if ver_id not in records or not KIND_RE.match(str(records[ver_id]["text"]))
    ]
    issues = [
        f"verification entry does not open by stating its kind: {ver_id} "
        f"(open its one-line definition with {', '.join(VERIFICATION_KINDS[:-1])} or "
        f"{VERIFICATION_KINDS[-1]} a named role)"
        for ver_id in missing
    ]
    return {"entries": len(ver_ids), "stating_kind": len(ver_ids) - len(missing),
            "missing": missing}, issues


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", type=Path, help="ScopeOfWork.md or its deliverable directory")
    parser.add_argument("--isolated-migration", action="store_true")
    parser.add_argument("--migration-authority", default="")
    parser.add_argument("--json", action="store_true", dest="as_json")
    parser.add_argument(
        "--require-verification-kind", action="store_true",
        help="Also require every VER definition to open by stating its kind; for contracts "
             "authored under INIT, since an unchanged entry that states none is not a failure",
    )
    args = parser.parse_args()

    deliverable = args.target if args.target.is_dir() else args.target.parent
    resolution = resolve_production_format(
        deliverable,
        isolated_migration=args.isolated_migration,
        migration_authority=args.migration_authority,
    )
    issues = list(resolution.issues)
    if not resolution.valid:
        issues.insert(0, f"format state is {resolution.state}")

    verification_kind = None
    if args.require_verification_kind and resolution.has_scope_of_work:
        try:
            verification_kind, kind_issues = verification_kind_report(deliverable / "ScopeOfWork.md")
            issues.extend(kind_issues)
        except (OSError, UnicodeError, SowError):
            # An unreadable contract is already reported by format resolution.
            pass

    report = {"target": str(args.target), "format": resolution.state, "valid": not issues, "issues": issues}
    if verification_kind is not None:
        report["verification_kind"] = verification_kind
    if args.as_json:
        print(json.dumps(report, indent=2, sort_keys=True))
    else:
        print(("PASS" if not issues else "FAIL") + f" format={resolution.state} target={args.target}")
        for issue in issues:
            print(f"- {issue}")
    return 0 if not issues else 1


if __name__ == "__main__":
    sys.exit(main())
