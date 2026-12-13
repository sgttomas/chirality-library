#!/usr/bin/env python3
"""Read-only cross-check of setup's files against the decomposition (XSU).

Reads Deliverables.csv under EXECUTION_ROOT/_Decomposition (or --registers-dir),
each ScopeOfWork.md frontmatter and each deliverable.yaml under
EXECUTION_ROOT/PKG-*/DEL-*, and the Allocation section of the main
decomposition document. Checks that each scope's identity and references agree
with the register, that no need runs against the phase hints, and that an
order Allocation declares ("MOD-03 order: DEL-04-03 > DEL-02-04") is carried
by needs. An order whose elements → joins is warned of and not read; an
order stated otherwise is not read. No input is modified; needs
are parsed with the tools.deliverables reader, whose queries are unchanged.
The usage contract is in tools/validation/README.md.

Exit 0: no errors (or warnings with --strict); 1: findings; 2: unusable input.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

_HERE = Path(__file__).resolve().parent
_REPO = _HERE.parents[1]
for _entry in (str(_HERE), str(_REPO)):
    if _entry not in sys.path:
        sys.path.insert(0, _entry)

from validate_decomposition_registers import (  # noqa: E402
    ALLOCATION,
    CLOSE_RE,
    DELIVERABLE_ID_RE,
    ERROR,
    WARNING,
    OperationalError,
    read_blocks,
    read_document,
    read_register,
    read_section,
    resolve_main_document,
    sow_common as _common,
    split_list,
    whole_identifier,
)


FAMILY = "XSU"
CHECKS: dict[str, tuple[str, str, str]] = {
    # code: (family, default severity, description)
    "XSU-001": (FAMILY, ERROR, "ScopeOfWork.md frontmatter deliverable_id is absent from Deliverables.csv"),
    "XSU-002": (FAMILY, ERROR, "ScopeOfWork.md frontmatter package_id differs from the Deliverable's PackageID in Deliverables.csv"),
    "XSU-003": (FAMILY, ERROR, "ScopeOfWork.md scope or objective references differ from the register row's CoversScopeItems or SupportsObjectives (a reference the frontmatter omits is a WARNING)"),
    "XSU-004": (FAMILY, ERROR, "A need's source Deliverable is in a strictly later phase than its consumer by the leading integer of each PhaseHint, outside a cycle of the needs graph"),
    "XSU-005": (FAMILY, ERROR, "An order declared in the Allocation section is carried by no need: the later Deliverable neither declares a need of the earlier nor reaches it"),
    "XSU-006": (FAMILY, WARNING, "An order declared in the Allocation section is carried only through other needs: the later Deliverable declares no need of the earlier"),
    "XSU-007": (FAMILY, WARNING, "An order declared in the Allocation section could not be read as whole DeliverableIDs joined by > or ->, so it was not checked"),
}

DELIVERABLE = r"DEL-\d+-\d+(?!\d)"
# An order is declared by the word "order" and a colon ahead of the chain.
ORDER_RE = re.compile(r"\border\b[`*_]*\s*:[`*_\s]*", re.IGNORECASE)
JOINER_RE = re.compile(r"\s*-?>\s*")
# The arrow → is not a joiner. An order whose elements it joins is reported as
# not read (issue 78) rather than passed over as prose.
ARROW = "\u2192"
SEPARATOR_RE = re.compile(r"(\s*(?:-?>|\u2192)\s*)")
# An inline code span; a declaration that opens inside one is an example.
CODE_SPAN_RE = re.compile(r"(`+)(?!`).+?(?<!`)\1(?!`)", re.DOTALL)
WRAP_RE = re.compile(r"[`*_\s]*")
SENTENCE_END_RE = re.compile(r"\.(?:\s|[`*_]*$)")
PHASE_RE = re.compile(r"\s*(\d+)")
REFERENCE_FIELDS = (
    ("project_scope_refs", "CoversScopeItems"),
    ("package_objective_refs", "SupportsObjectives"),
)


def finding(code: str, path: str, detail: str, row_id: str | None = None,
            line: int | None = None, severity: str | None = None) -> dict:
    return {"code": code, "family": FAMILY, "severity": severity or CHECKS[code][1],
            "path": path, "line": line, "row_id": row_id, "detail": detail}


def load_needs(execution_root: Path) -> dict[str, dict]:
    """Each PKG-*/DEL-*/deliverable.yaml, parsed by the tools.deliverables reader."""
    try:
        from tools.deliverables import cli
    except ImportError as exc:
        raise OperationalError(f"tools.deliverables reader unavailable (PyYAML required): {exc}") from exc
    documents: dict[str, dict] = {}
    errors: list[str] = []
    for path in sorted(execution_root.glob("PKG-*/DEL-*/deliverable.yaml")):
        source = path.relative_to(execution_root).as_posix()
        locality = cli.LOCALITY_ID.fullmatch(path.parent.name)
        try:
            parsed = cli.parse(path.read_text(encoding="utf-8"), source,
                               expected_id=locality.group(1) if locality else None)
            if parsed["id"] in documents:
                raise cli.Invalid(f"{source}: duplicate identity {parsed['id']}")
            documents[parsed["id"]] = dict(parsed, source=source)
        except (cli.Invalid, OSError, UnicodeError, RecursionError) as exc:
            errors.append(str(exc))
    if errors:
        raise OperationalError("deliverable.yaml unusable: " + "; ".join(errors))
    return documents


def needs_graph(documents: dict[str, dict]) -> tuple[dict[str, set[str]], dict[str, int]]:
    """Each Deliverable's declared sources and, for each one in a cycle, its cycle's index.

    The sources are read from the consumer's own declaration, whether or not
    the source Deliverable has a file. Cycles are those the deliverables check
    query reports, which holds only Deliverables that have one.
    """
    from tools.deliverables import cli
    from tools.deliverables.graph import find_sccs
    rows = [dict(need, consumer=identifier)
            for identifier, document in documents.items() for need in document["needs"]]
    cycles = find_sccs(cli.graph_of(rows, documents), documents)
    cycle_of = {member: index for index, cycle in enumerate(cycles) for member in cycle}
    sources = {
        identifier: {need["from"] for need in document["needs"]
                     if re.fullmatch(DELIVERABLE, need["from"]) and need.get("direction") != "downstream"}
        for identifier, document in documents.items()
    }
    return sources, cycle_of


def reaches(graph: dict[str, set[str]], origin: str, target: str) -> bool:
    seen, pending = {origin}, [origin]
    while pending:
        for supplier in graph.get(pending.pop(), ()):
            if supplier == target:
                return True
            if supplier not in seen:
                seen.add(supplier)
                pending.append(supplier)
    return False


def check_scopes(execution_root: Path, register: dict[str, dict[str, str]],
                 register_path: str, findings: list[dict]) -> int:
    """XSU-001 to XSU-003 — each scope's frontmatter against its register row."""
    scopes = sorted(execution_root.glob("PKG-*/DEL-*/ScopeOfWork.md"))
    unreadable: list[str] = []
    for scope in scopes:
        path = scope.relative_to(execution_root).as_posix()
        try:
            frontmatter, _ = _common.parse_frontmatter(scope.read_text(encoding="utf-8"))
        except (OSError, UnicodeError, _common.SowError) as exc:
            unreadable.append(f"{path}: {exc}")
            continue
        deliverable_id = str(frontmatter.get("deliverable_id", "")).strip()
        row = register.get(deliverable_id)
        if row is None:
            findings.append(finding(
                "XSU-001", path,
                f"deliverable_id {deliverable_id!r} is absent from {register_path}",
                row_id=deliverable_id or None))
            continue
        package_id = str(frontmatter.get("package_id", "")).strip()
        register_package = (row.get("PackageID") or "").strip()
        if package_id != register_package:
            findings.append(finding(
                "XSU-002", path,
                f"{deliverable_id} package_id {package_id!r} vs {register_path} "
                f"PackageID {register_package!r}", row_id=deliverable_id))
        for field, column in REFERENCE_FIELDS:
            if column not in row:
                continue
            value = frontmatter.get(field, [])
            declared = [str(item).strip() for item in (value if isinstance(value, list) else [value])
                        if str(item).strip()]
            held = split_list(row.get(column))
            for reference in dict.fromkeys(declared):
                if reference not in held:
                    findings.append(finding(
                        "XSU-003", path,
                        f"{deliverable_id} {field} names {reference}, which the register "
                        f"row's {column} does not hold", row_id=deliverable_id))
            for reference in dict.fromkeys(held):
                if reference not in declared:
                    findings.append(finding(
                        "XSU-003", path,
                        f"{deliverable_id} {field} omits {reference}, which the register "
                        f"row's {column} holds", row_id=deliverable_id, severity=WARNING))
    if unreadable:
        raise OperationalError("ScopeOfWork.md frontmatter unusable: " + "; ".join(unreadable))
    return len(scopes)


def check_phases(documents: dict[str, dict], register: dict[str, dict[str, str]],
                 cycle_of: dict[str, int], findings: list[dict]) -> dict[str, int]:
    """XSU-004 — no need runs from an earlier phase to a strictly later one."""
    def phase(deliverable_id: str) -> int | None:
        row = register.get(deliverable_id)
        match = PHASE_RE.match(row.get("PhaseHint") or "") if row is not None else None
        return int(match.group(1)) if match else None

    compared = not_compared = 0
    for consumer, document in sorted(documents.items()):
        for index, need in enumerate(document["needs"]):
            source = need["from"]
            if not re.fullmatch(DELIVERABLE, source) or need.get("direction") == "downstream":
                continue
            consumer_phase, source_phase = phase(consumer), phase(source)
            if consumer_phase is None or source_phase is None:
                not_compared += 1
                continue
            compared += 1
            same_cycle = consumer in cycle_of and cycle_of.get(source) == cycle_of[consumer]
            if source_phase > consumer_phase and not same_cycle:
                findings.append(finding(
                    "XSU-004", f"{document['source']}#needs[{index}]",
                    f"{consumer} (phase {consumer_phase}) declares a need of {source} "
                    f"(phase {source_phase}), a strictly later phase", row_id=consumer))
    return {"deliverable_needs_compared": compared, "deliverable_needs_not_compared": not_compared}


def read_chain(parts: list[str]) -> list[str]:
    """The whole DeliverableIDs the joined parts name, or [] if any part is not one.

    Only the last element may be followed by words, and those may name no
    further Deliverable.
    """
    chain: list[str] = []
    for index, part in enumerate(parts):
        element = whole_identifier(DELIVERABLE_ID_RE, part, WRAP_RE.match(part).end())
        rest = part[CLOSE_RE.match(part, element[1]).end():] if element else ""
        if element is None or (DELIVERABLE_ID_RE.search(rest) if index == len(parts) - 1
                               else rest.strip()):
            return []
        chain.append(element[0])
    return chain


def arrow_order(clause: str) -> bool:
    """Whether the clause opens with whole DeliverableIDs that → joins.

    The chain is followed from the start of the clause while each separator
    (>, -> or →) is followed by a whole DeliverableID; an element followed by
    other words ends it. Only a separator inside that chain counts, so an arrow
    in words after the chain does not.
    """
    parts = SEPARATOR_RE.split(clause)
    elements, separators = parts[::2], parts[1::2]
    length = 0
    for element in elements:
        found = whole_identifier(DELIVERABLE_ID_RE, element, WRAP_RE.match(element).end())
        if found is None:
            break
        length += 1
        if element[CLOSE_RE.match(element, found[1]).end():].strip():
            break
    return length >= 2 and any(separator.strip() == ARROW for separator in separators[:length - 1])


def read_orders(section: list[tuple[int, str]]) -> tuple[list[tuple[int, list[str]]], list[tuple[int, str, str | None]]]:
    """The orders the section declares: chains read, and declarations not read.

    An order is read where a list item or a table cell declares it with the
    word "order" and a colon ahead of DeliverableIDs joined by > or ->
    ("MOD-03 order: DEL-04-03 > DEL-02-04"); the chain may wrap within the
    item, and ends at the end of its sentence or where the next declaration
    begins. Every element must be a whole DeliverableID: a declaration that
    uses a joiner and has any other element, or none that is one, is returned
    as not read, never as a shorter chain. A declaration whose chain of whole
    DeliverableIDs uses → between two of them is also returned as not read,
    with the arrow. Headings, fenced code, blockquotes, a declaration that
    opens inside an inline code span, and prose outside a list item or cell are
    not read, and neither is a declared order that uses no joiner at all. Each
    result carries the line on which its declaration opens.
    """
    rows, items = read_blocks(section)
    texts = [(item["line"], item["text"]) for item in items]
    texts += [(row["line"], cell) for row in rows for cell in row["cells"]]
    chains: list[tuple[int, list[str]]] = []
    unread: list[tuple[int, str, str | None]] = []
    for first_line, text in sorted(texts):
        spans = [match.span() for match in CODE_SPAN_RE.finditer(text)]
        declarations = [match for match in ORDER_RE.finditer(text)
                        if not any(start < match.start() < end for start, end in spans)]
        for index, declaration in enumerate(declarations):
            end = declarations[index + 1].start() if index + 1 < len(declarations) else len(text)
            clause = SENTENCE_END_RE.split(text[declaration.end():end], maxsplit=1)[0]
            declared = " ".join(text[declaration.start():end].split())[:120]
            line = first_line + text.count("\n", 0, declaration.start())
            if arrow_order(clause):
                unread.append((line, declared, ARROW))
                continue
            parts = JOINER_RE.split(clause)
            if len(parts) < 2:
                continue  # no joiner: an order stated in prose
            chain = read_chain(parts)
            if chain:
                chains.append((line, chain))
            else:
                unread.append((line, declared, None))
    return chains, unread


def check_orders(chains: list[tuple[int, list[str]]], documents: dict[str, dict],
                 graph: dict[str, set[str]], path: str, findings: list[dict]) -> dict[str, int]:
    """XSU-005 and XSU-006 — each adjacent pair of a chain is carried by a need."""
    checked = without_declaration = 0
    seen: set[tuple[str, str]] = set()
    for line, chain in chains:
        for earlier, later in zip(chain, chain[1:]):
            if earlier == later or (earlier, later) in seen:
                continue
            seen.add((earlier, later))
            if later not in documents:
                without_declaration += 1
                continue
            checked += 1
            if earlier in graph.get(later, ()):
                continue
            if reaches(graph, later, earlier):
                findings.append(finding(
                    "XSU-006", path,
                    f"order {earlier} > {later}: {later} declares no need of {earlier} and "
                    f"reaches it only through other needs", row_id=later, line=line))
            else:
                findings.append(finding(
                    "XSU-005", path,
                    f"order {earlier} > {later}: {later} declares no need of {earlier}",
                    row_id=later, line=line))
    return {"order_pairs_checked": checked,
            "order_pairs_without_deliverable_yaml": without_declaration}


def run(execution_root: Path, registers_dir: Path | None = None,
        main_document: Path | None = None) -> dict:
    execution_root = Path(execution_root)
    if not execution_root.is_dir():
        raise OperationalError(f"EXECUTION_ROOT is not a directory: {execution_root}")
    if registers_dir is not None and not Path(registers_dir).is_dir():
        raise OperationalError(f"--registers-dir is not a directory: {registers_dir}")
    decomposition = Path(registers_dir) if registers_dir is not None else execution_root / "_Decomposition"
    deliverables_path = decomposition / "Deliverables.csv"
    register = {
        (row.get("DeliverableID") or "").strip(): row
        for row in read_register(deliverables_path)
        if (row.get("DeliverableID") or "").strip()
    } if deliverables_path.is_file() else None

    findings: list[dict] = []
    skipped: list[str] = []
    summary: dict[str, object] = {}
    documents = load_needs(execution_root)
    graph, cycle_of = needs_graph(documents)
    summary["deliverable_yaml_read"] = len(documents)

    summary["scopes_found"] = len(list(execution_root.glob("PKG-*/DEL-*/ScopeOfWork.md")))
    if register is None:
        skipped.append("XSU-001 to XSU-004 (Deliverables.csv absent; no ScopeOfWork.md was read)")
        summary["scopes_read"] = 0
    else:
        summary["scopes_read"] = check_scopes(
            execution_root, register, os.path.relpath(deliverables_path, execution_root), findings)
        summary.update(check_phases(documents, register, cycle_of, findings))

    document_path = None
    try:
        document_path = resolve_main_document(decomposition, main_document)
    except OperationalError as exc:
        if main_document is not None:
            raise
        skipped.append(f"XSU-005 to XSU-007 ({exc})")
    if document_path is not None:
        section = read_section(read_document(document_path), ALLOCATION)
        if section is None:
            skipped.append("XSU-005 to XSU-007 (the main document has no Allocation section)")
        else:
            chains, unread = read_orders(section)
            relative = os.path.relpath(document_path, execution_root)
            summary["order_chains_read"] = len(chains)
            summary["order_declarations_not_read"] = len(unread)
            for line, text, arrow in unread:
                hint = f"; {arrow!r} is not a joiner: write > or ->" if arrow else ""
                findings.append(finding(
                    "XSU-007", relative,
                    f"declared order could not be read and was not checked: {text!r}{hint}", line=line))
            summary.update(check_orders(chains, documents, graph, relative, findings))

    by_code: dict[str, int] = {}
    for item in findings:
        by_code[item["code"]] = by_code.get(item["code"], 0) + 1
    return {
        "tool": "validate_setup_crosschecks.py",
        "execution_root": str(execution_root), "registers_dir": str(decomposition),
        "main_document": str(document_path) if document_path is not None else None,
        "families": [FAMILY],
        "deliverables_declared": len(register) if register is not None else 0,
        "summary": summary,
        "findings_by_code": dict(sorted(by_code.items())),
        "error_count": sum(item["severity"] == ERROR for item in findings),
        "warning_count": sum(item["severity"] == WARNING for item in findings),
        "skipped": skipped, "findings": findings,
    }


SUMMARY_LABELS = (
    ("scopes_found", "ScopeOfWork.md found"),
    ("scopes_read", "ScopeOfWork.md read"),
    ("deliverable_yaml_read", "deliverable.yaml read"),
    ("deliverable_needs_compared", "Needs of a Deliverable compared by phase"),
    ("deliverable_needs_not_compared", "Needs of a Deliverable not compared (a PhaseHint without a leading integer, or no register row)"),
    ("order_chains_read", "Order chains read in Allocation (declared with \"order:\", joined by > or ->)"),
    ("order_declarations_not_read", "Order declarations not read (an element is not a whole DeliverableID, or → joins them)"),
    ("order_pairs_checked", "Order pairs checked"),
    ("order_pairs_without_deliverable_yaml", "Order pairs not checked (the later Deliverable has no deliverable.yaml)"),
)


def print_report(report: dict, max_per_code: int) -> None:
    print(f"Setup cross-check — {report['execution_root']}")
    print(f"  Families: {', '.join(report['families'])}")
    print(f"  Deliverables declared: {report['deliverables_declared']}")
    if report["main_document"]:
        print(f"  Main document: {report['main_document']}")
    for key, label in SUMMARY_LABELS:
        if key in report["summary"]:
            print(f"  {label}: {report['summary'][key]}")
    for note in report["skipped"]:
        print(f"  SKIPPED: {note}")

    if report["findings"]:
        print("\nFindings")
        shown: dict[str, int] = {}
        for item in report["findings"]:
            code = item["code"]
            shown[code] = shown.get(code, 0) + 1
            if shown[code] > max_per_code:
                continue
            locator = item["path"] + (f":{item['line']}" if item["line"] is not None else "")
            ident = f" [{item['row_id']}]" if item["row_id"] else ""
            print(f"  {item['severity']} {code} {locator}{ident} — {item['detail']}")
        for code, count in sorted(report["findings_by_code"].items()):
            if count > max_per_code:
                print(f"  ... {code}: {count - max_per_code} further occurrence(s) suppressed "
                      f"(--max-per-code {max_per_code}; full list in --json)")

    print("\nSummary by check code")
    if report["findings_by_code"]:
        for code, count in sorted(report["findings_by_code"].items()):
            print(f"  {code}  {count:>5}  {CHECKS[code][2]}")
    else:
        print("  (none)")
    print(f"\n  ERROR findings:   {report['error_count']}")
    print(f"  WARNING findings: {report['warning_count']}")


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("execution_root", nargs="?", help="Project execution root")
    parser.add_argument("--json", dest="json_out", help="Write the full report as JSON")
    parser.add_argument("--registers-dir", help="Companion register folder (default: EXECUTION_ROOT/_Decomposition)")
    parser.add_argument("--main-document",
                        help="Main decomposition document (default: the one Markdown file in the "
                             "register folder holding a structure section heading)")
    parser.add_argument("--strict", action="store_true", help="Exit 1 on warnings as well as errors")
    parser.add_argument("--max-per-code", type=int, default=20, help="Human-readable finding cap per code")
    parser.add_argument("--list-checks", action="store_true", help="Print the check catalogue and exit")
    return parser.parse_args(argv)


def main(argv: list[str]) -> int:
    args = parse_args(argv)

    if args.list_checks:
        print(f"{'code':<10}{'family':<8}{'severity':<9}description")
        for code, (family, severity, description) in CHECKS.items():
            print(f"{code:<10}{family:<8}{severity:<9}{description}")
        return 0

    if not args.execution_root:
        print("ERROR: EXECUTION_ROOT is required (or use --list-checks)", file=sys.stderr)
        return 2

    try:
        report = run(
            Path(args.execution_root),
            registers_dir=Path(args.registers_dir) if args.registers_dir else None,
            main_document=Path(args.main_document) if args.main_document else None,
        )
    except OperationalError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    print_report(report, args.max_per_code)

    if args.json_out:
        out_path = Path(args.json_out)
        try:
            out_path.parent.mkdir(parents=True, exist_ok=True)
            out_path.write_text(json.dumps(report, indent=2, sort_keys=False) + "\n", encoding="utf-8")
        except OSError as exc:
            print(f"ERROR: report not written: {out_path}: {exc.strerror or exc}", file=sys.stderr)
            return 2
        print(f"\n  JSON report: {out_path}")

    if report["error_count"]:
        return 1
    if args.strict and report["warning_count"]:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
