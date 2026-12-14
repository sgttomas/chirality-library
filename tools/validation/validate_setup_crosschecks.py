#!/usr/bin/env python3
"""Read-only cross-check of setup's files against the decomposition (XSU).

Reads Deliverables.csv under EXECUTION_ROOT/_Decomposition (or --registers-dir),
each ScopeOfWork.md frontmatter and each deliverable.yaml under
EXECUTION_ROOT/PKG-*/DEL-*, and the Allocation section of the main
decomposition document. Checks that each scope's identity and references agree
with the register, that no need runs against the phase hints, and that an
order Allocation declares ("MOD-03 order: DEL-04-03 > DEL-02-04") is carried
by needs. Unsupported symbolic separators such as → and ⇒ leave the
whole declaration unchecked and produce a warning. No input is modified; needs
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
# Look for symbolic separators between whole IDs, without trying to enumerate
# arrows. Words between IDs belong to prose. Only JOINER_RE permits a check.
SEPARATOR_RE = re.compile(r"[\W_]+")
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


def check_scopes(execution_root: Path, scopes: list[Path], register: dict[str, dict[str, str]],
                 register_path: str, findings: list[dict]) -> list[dict]:
    """XSU-001 to XSU-003 — each scope's frontmatter against its register row."""
    coverage = []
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
        coverage.append({"path": path, "id": deliverable_id, "row_found": row is not None,
                         "missing_columns": [column for _, column in REFERENCE_FIELDS
                                             if row is not None and column not in row]})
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
    return coverage


def check_phases(documents: dict[str, dict], register: dict[str, dict[str, str]] | None,
                 cycle_of: dict[str, int], findings: list[dict], summary: dict) -> dict[str, dict]:
    """XSU-004 — no need runs from an earlier phase to a strictly later one."""
    def phase(deliverable_id: str) -> int | None:
        row = register.get(deliverable_id) if register is not None else None
        match = PHASE_RE.match(row.get("PhaseHint") or "") if row is not None else None
        return int(match.group(1)) if match else None

    declarations = {}
    compared = not_compared = 0
    for consumer, document in sorted(documents.items()):
        needs = []
        declarations[consumer] = {"path": document["source"], "needs": needs}
        for index, need in enumerate(document["needs"]):
            source = need["from"]
            entry = {"index": index, "from": source, "compared": False}
            needs.append(entry)
            if not re.fullmatch(DELIVERABLE, source) or need.get("direction") == "downstream":
                entry["reason"] = ("downstream obligation" if need.get("direction") == "downstream"
                                   else "unknown source" if source == "unknown" else "non-deliverable source")
                continue
            if register is None:
                entry["reason"] = "Deliverables.csv absent"
                continue
            consumer_phase, source_phase = phase(consumer), phase(source)
            entry.update(consumer_phase=consumer_phase, source_phase=source_phase)
            if consumer_phase is None or source_phase is None:
                entry["reason"] = ", ".join(
                    f"{role} " + ("has no register row" if key not in register
                                  else "has no numeric PhaseHint")
                    for role, key, number in (("consumer", consumer, consumer_phase), ("source", source, source_phase))
                    if number is None)
                not_compared += 1
                continue
            compared += 1
            same_cycle = consumer in cycle_of and cycle_of.get(source) == cycle_of[consumer]
            entry.update(compared=True, same_cycle=same_cycle)
            if source_phase > consumer_phase and not same_cycle:
                findings.append(finding(
                    "XSU-004", f"{document['source']}#needs[{index}]",
                    f"{consumer} (phase {consumer_phase}) declares a need of {source} "
                    f"(phase {source_phase}), a strictly later phase", row_id=consumer))
    if register is not None:
        summary.update(deliverable_needs_compared=compared, deliverable_needs_not_compared=not_compared)
    return declarations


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


def order_prefix(clause: str) -> tuple[list[str], str | None]:
    """Collect whole opening IDs and the first unsupported separator between them.

    Stop at words or a malformed ID. A separator only counts once both ends
    are known, so an arrow in a note after a chain does not spoil the order.
    """
    ids = []
    pos = 0
    separator = unsupported = None
    while True:
        element = whole_identifier(DELIVERABLE_ID_RE, clause, WRAP_RE.match(clause, pos).end())
        if element is None:
            break
        ids.append(element[0])
        if separator is not None and not JOINER_RE.fullmatch(separator) and unsupported is None:
            unsupported = separator
        gap = SEPARATOR_RE.match(clause, CLOSE_RE.match(clause, element[1]).end())
        if gap is None:
            break
        separator = re.sub(r"[`*_]", "", gap.group()).strip()
        pos = gap.end()
    return ids, unsupported


def read_orders(section: list[tuple[int, str]], path: str) -> list[dict]:
    """Keep every Allocation declaration with its source, including unread ones.

    A chain can wrap in a list item, and ends at the end of its sentence or
    before the next declaration in the same item or cell. Never check a
    shorter chain when part of a declaration is unreadable.
    """
    rows, items = read_blocks(section)
    texts = [(item["line"], item["text"]) for item in items]
    texts += [(row["line"], cell) for row in rows for cell in row["cells"]]
    orders = []
    for line, text in sorted(texts, key=lambda item: item[0]):
        declarations = list(ORDER_RE.finditer(text))
        for index, declaration in enumerate(declarations):
            end = len(text)
            if index + 1 < len(declarations):
                # Stop before the next declaration, and before its label where
                # a semicolon separates the two.
                end = declarations[index + 1].start()
                semicolon = text.rfind(";", declaration.end(), end)
                end = semicolon if semicolon != -1 else end
            clause = SENTENCE_END_RE.split(text[declaration.end():end], maxsplit=1)[0]
            declared = " ".join(text[declaration.start():end].split())
            ids, unsupported = order_prefix(clause)
            parts = JOINER_RE.split(clause)
            if unsupported is None and len(parts) == 1:
                status = "prose"
            else:
                chain = read_chain(parts) if unsupported is None else []
                status = "read" if chain else "unread"
                if chain:
                    ids = chain
            orders.append({"path": path, "line": line, "text": declared, "status": status,
                           "separator": unsupported, "ids": ids, "pairs": []})
    return orders


def check_orders(orders: list[dict], declarations: dict[str, dict],
                 graph: dict[str, set[str]], findings: list[dict]) -> dict[str, int]:
    """XSU-005 to XSU-007 — report each declaration and each comparison once."""
    checked = without_declaration = 0
    seen: set[tuple[str, str]] = set()
    for order in orders:
        if order["status"] == "unread":
            separator = order["separator"]
            hint = ""
            if separator is not None:
                reason = f"{separator!r} is not a joiner" if separator else "missing joiner"
                hint = f"; {reason}: write > or ->"
            findings.append(finding(
                "XSU-007", order["path"],
                f"declared order could not be read and was not checked: {order['text'][:120]!r}{hint}",
                line=order["line"]))
    for order in orders:
        if order["status"] != "read":
            continue
        path, line, chain = order["path"], order["line"], order["ids"]
        for earlier, later in zip(chain, chain[1:]):
            pair = {"earlier": earlier, "later": later, "compared": False}
            order["pairs"].append(pair)
            if earlier == later or (earlier, later) in seen:
                pair["result"] = "self" if earlier == later else "duplicate"
                continue
            seen.add((earlier, later))
            if later not in declarations:
                pair["result"] = "missing_declaration"
                without_declaration += 1
                continue
            checked += 1
            receiver = declarations[later]
            pair.update(compared=True, declaration=receiver["path"])
            if earlier in graph.get(later, ()):
                pair.update(result="direct", need_indices=[
                    need["index"] for need in receiver["needs"] if need["from"] == earlier])
            elif reaches(graph, later, earlier):
                pair["result"] = "indirect"
                findings.append(finding(
                    "XSU-006", path,
                    f"order {earlier} > {later}: {later} declares no need of {earlier} and "
                    f"reaches it only through other needs", row_id=later, line=line))
            else:
                pair["result"] = "missing_need"
                findings.append(finding(
                    "XSU-005", path,
                    f"order {earlier} > {later}: {later} declares no need of {earlier}",
                    row_id=later, line=line))
    return {"order_chains_read": sum(order["status"] == "read" for order in orders),
            "order_declarations_not_read": sum(order["status"] == "unread" for order in orders),
            "order_pairs_checked": checked,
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

    scopes = sorted(execution_root.glob("PKG-*/DEL-*/ScopeOfWork.md"))
    summary["scopes_found"] = len(scopes)
    register_path = os.path.relpath(deliverables_path, execution_root)
    if register is None:
        skipped.append("XSU-001 to XSU-004 (Deliverables.csv absent; no ScopeOfWork.md was read)")
        summary["scopes_read"] = 0
        scope_rows = [{"path": scope.relative_to(execution_root).as_posix(), "id": None}
                      for scope in scopes]
    else:
        scope_rows = check_scopes(execution_root, scopes, register, register_path, findings)
        summary["scopes_read"] = len(scope_rows)
    declarations = check_phases(documents, register, cycle_of, findings, summary)

    document_path = None
    orders = None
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
            orders = read_orders(section, os.path.relpath(document_path, execution_root))
            summary.update(check_orders(orders, declarations, graph, findings))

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
        "coverage": {"register_path": register_path,
                     "register_ids": list(register) if register is not None else None,
                     "scopes": scope_rows, "declarations": declarations, "orders": orders},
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
    ("order_declarations_not_read", "Order declarations not read (invalid element or unsupported separator)"),
    ("order_pairs_checked", "Order pairs checked"),
    ("order_pairs_without_deliverable_yaml", "Order pairs not checked (the later Deliverable has no deliverable.yaml)"),
)


def print_coverage(coverage: dict) -> None:
    orders = coverage["orders"]
    if orders is not None:
        print("\nAllocation order coverage")
        if not orders:
            print("  No order declared in an Allocation list item or table cell.")
        for order in orders:
            locator = f"{order['path']}:{order['line']}"
            if order["status"] != "read":
                print(f"  SKIPPED ({order['status']}) {locator} — {order['text']}")
            for pair in order["pairs"]:
                result = pair["result"].replace("_", " ")
                if pair["compared"]:
                    indices = ", ".join(f"#needs[{index}]" for index in pair.get("need_indices", []))
                    result = f"compared ({result}) {pair['declaration']}{indices}"
                else:
                    result = f"SKIPPED ({result})"
                print(f"  {pair['earlier']} > {pair['later']} — {result} — {locator}")

    print("\nScopes and declarations")
    ids = coverage["register_ids"]
    print(f"  {coverage['register_path']} — " + ("absent" if ids is None else ", ".join(ids) or "no IDs"))
    for scope in coverage["scopes"]:
        if scope["id"] is None:
            result = "SKIPPED (register absent)"
        elif not scope["row_found"]:
            result = f"{scope['id']} absent from register"
        else:
            result = f"compared with {scope['id']}"
            if scope["missing_columns"]:
                result += ", SKIPPED missing columns " + ", ".join(scope["missing_columns"])
        print(f"  {scope['path']} — {result}")

    declarations = coverage["declarations"]
    if ids is not None:
        for label, present in (("ScopeOfWork.md", {scope["id"] for scope in coverage["scopes"]}),
                               ("deliverable.yaml", declarations.keys())):
            missing = sorted(set(ids) - present)
            if missing:
                print(f"  No {label} for " + ", ".join(missing))
    for consumer, declaration in declarations.items():
        print(f"  {consumer} {declaration['path']}" + ("" if declaration["needs"] else " — no needs declared"))
        groups = {}
        for need in declaration["needs"]:
            if need["compared"]:
                label = f"phases compared (consumer {need['consumer_phase']}, source {need['source_phase']})"
                if need["same_cycle"]:
                    label += " (cycle exemption)"
            else:
                label = f"phase SKIPPED ({need['reason']})"
            groups.setdefault(label, []).append(f"[{need['index']}] {need['from']}")
        for label, sources in groups.items():
            print(f"    {label} — needs " + ", ".join(sources))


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
    print_coverage(report["coverage"])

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
