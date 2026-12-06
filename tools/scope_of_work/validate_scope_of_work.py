#!/usr/bin/env python3
"""Validate candidate ScopeOfWork.md documents and resolve deliverable format."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

from common import (
    MATRIX_COLUMNS,
    SowError,
    fenced_code_lines,
    load_catalog,
    parse_sow,
    resolve_production_format,
    section_text,
)
from derive_review_checklist import definition_records

# The kinds a verification entry states, as scope-of-work's "Verification
# entries" names them. An entry that combines kinds opens with one of them.
VERIFICATION_KINDS = ("Executable check", "Comparison with a named reference", "Judgment by")
KIND_RE = re.compile(
    r"[`*_]*(?:" + "|".join(re.escape(kind) for kind in VERIFICATION_KINDS) + r")\b",
    re.IGNORECASE,
)
# References that may come before the kind ("AC-001, executable check (...)").
# Only the entry's own criteria are allowed there: AC identifiers that the
# Output and Evaluation Matrix links to the entry.
PREFIX_RE = re.compile(r"(?:[`*_]*[A-Z]+-\d+[`*_]*\s*(?:,|;|:|and\b|&|\u2014|\u2013|-)?\s*)*")
LOCAL_ID_RE = re.compile(r"[A-Z]+-\d+")


def matrix_criteria(body: str, width: int) -> dict[str, set[str]]:
    """For each VER identifier, the AC identifiers its matrix rows link to it.

    Only the rows of the matrix itself are read: the table that opens with the
    matrix's header, up to the first line that is not a table row. A fenced
    example, a quoted row or a later table in the section links nothing.
    """
    linked: dict[str, set[str]] = {}
    lines = section_text(body, "Output and Evaluation Matrix").splitlines()
    in_matrix = False
    for line, fenced in zip(lines, fenced_code_lines(lines)):
        if fenced or not line.strip().startswith("|"):
            if in_matrix:
                break
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if not in_matrix:
            if tuple(cells) != MATRIX_COLUMNS:
                break  # the section's first table is not the matrix
            in_matrix = True
            continue
        if len(cells) < 5 or not re.fullmatch(rf"OUT-\d{{{width}}}", cells[0]):
            continue
        criteria = re.findall(rf"\bAC-\d{{{width}}}\b", cells[3])
        for ver_id in re.findall(rf"\bVER-\d{{{width}}}\b", cells[4]):
            linked.setdefault(ver_id, set()).update(criteria)
    return linked


def verification_kind_report(sow_path: Path) -> tuple[dict[str, object], list[str]]:
    """Which VER definitions open their one-line definition by stating a kind."""
    doc = parse_sow(sow_path)
    width = load_catalog().width
    ver_ids = list(dict.fromkeys(item for item in doc.definitions if item.startswith("VER-")))
    records = definition_records(doc, ("VER",), width)
    linked = matrix_criteria(doc.body, width)
    missing: list[str] = []
    foreign: dict[str, list[str]] = {}
    for ver_id in ver_ids:
        text = str(records[ver_id]["text"]) if ver_id in records else ""
        prefix = PREFIX_RE.match(text)
        if not KIND_RE.match(text, prefix.end()):
            missing.append(ver_id)
            continue
        others = [reference for reference in LOCAL_ID_RE.findall(prefix.group(0))
                  if reference not in linked.get(ver_id, set())]
        if others:
            foreign[ver_id] = others
    issues = [
        f"verification entry does not open by stating its kind: {ver_id} "
        f"(open its one-line definition with {', '.join(VERIFICATION_KINDS[:-1])} or "
        f"{VERIFICATION_KINDS[-1]} a named role)"
        if ver_id in missing else
        f"verification entry puts a reference that is not one of its own criteria before its "
        f"kind: {ver_id} ({', '.join(foreign[ver_id])}; only AC identifiers the Output and "
        f"Evaluation Matrix links to it may come first)"
        for ver_id in ver_ids if ver_id in missing or ver_id in foreign
    ]
    return {"entries": len(ver_ids), "stating_kind": len(ver_ids) - len(missing) - len(foreign),
            "missing": missing, "prefix_not_own_criteria": sorted(foreign)}, issues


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
