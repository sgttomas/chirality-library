#!/usr/bin/env python3
"""Read-only cross-check of decomposition companion registers (XRG, STR).

XRG (the default family) checks Deliverables.csv, ScopeLedger.csv and optional
ContextBudgetQA.csv under EXECUTION_ROOT/_Decomposition, or --registers-dir.
Every scope item has one Package home; supporting deliverables may belong to
other Packages. Retains the XRG check codes and scope/objective/context
assertions. STR (--families XRG,STR) reads the main decomposition document's
Product Structure, Allocation and Examination and Integrated Path sections
against Deliverables.csv. Dependency declarations, locality layout and
lifecycle are outside this validator: query consumer-local needs with
tools.deliverables. No input is modified.

Exit 0: no errors (or warnings with --strict); 1: findings; 2: unusable input.
"""
from __future__ import annotations

import argparse
import csv
import importlib.util
import json
import os
import re
import sys
from pathlib import Path

# The one fence reader, shared with the Scope-of-Work tools and the setup
# cross-check so that what counts as fenced code cannot differ between them.
_COMMON_PATH = Path(__file__).resolve().parents[1] / "scope_of_work" / "common.py"
_spec = importlib.util.spec_from_file_location("chirality_scope_of_work_common", _COMMON_PATH)
if _spec is None or _spec.loader is None:
    raise ImportError(f"cannot load Scope-of-Work common module: {_COMMON_PATH}")
sow_common = sys.modules.get(_spec.name) or importlib.util.module_from_spec(_spec)
if _spec.name not in sys.modules:
    sys.modules[_spec.name] = sow_common
    _spec.loader.exec_module(sow_common)
fenced_code_lines = sow_common.fenced_code_lines

ERROR = "ERROR"
WARNING = "WARNING"
FAMILIES = ("XRG", "STR")
DEFAULT_FAMILIES = ("XRG",)

CHECKS: dict[str, tuple[str, str, str]] = {
    # code: (family, default severity, description)
    "XRG-001": ("XRG", ERROR, "ScopeLedger DeliverableIDs names a deliverable absent from Deliverables.csv"),
    "XRG-002": ("XRG", ERROR, "Deliverables CoversScopeItems names a scope item absent from ScopeLedger.csv"),
    "XRG-003": ("XRG", ERROR, "Scope-coverage link is non-reciprocal between ScopeLedger.csv and Deliverables.csv"),
    "XRG-004": ("XRG", WARNING, "Ledger item's home Package holds none of its linked deliverables (supporting deliverables in other Packages are allowed)"),
    "XRG-005": ("XRG", ERROR, "Scope item's ObjectiveIDs are not propagated to the covering deliverable's SupportsObjectives"),
    "XRG-006": ("XRG", WARNING, "IN-scope ledger item has no DeliverableIDs"),
    "XRG-007": ("XRG", ERROR, "Non-IN ledger item carries DeliverableIDs"),
    "XRG-008": ("XRG", WARNING, "Deliverables.csv row has a blank PhaseHint"),
    "XRG-009": ("XRG", ERROR, "ContextBudgetQA.csv and Deliverables.csv cover different deliverable sets"),
    "XRG-010": ("XRG", ERROR, "ContextEnvelope disagrees between ContextBudgetQA.csv and Deliverables.csv"),
    "XRG-011": ("XRG", ERROR, "IN-scope ledger item has no PackageID"),
    # XRG-012 (D-GOV-47: WARNING when an OUT/TBD item carried a PackageID) is
    # retired by D-GOV-48 and not reused; an OUT/TBD item with a PackageID now
    # conforms, and XRG-013 reports the opposite case.
    "XRG-013": ("XRG", WARNING, "OUT or TBD ledger item has no PackageID (D-GOV-48: every scope item has one Package home)"),
    "XRG-014": ("XRG", ERROR, "Ledger item names more than one PackageID (D-GOV-48: exactly one Package home)"),
    "XRG-015": ("XRG", WARNING, "Ledger item's PackageID names no Package found in Deliverables.csv"),
    "STR-001": ("STR", ERROR, "Deliverables.csv DeliverableID has no entry of its own (a table row or list item it opens) in the main document's Allocation section"),
    "STR-002": ("STR", ERROR, "Deliverables.csv DeliverableID has no entry of its own (a table row or list item it opens) in the main document's Examination and Integrated Path section"),
    "STR-003": ("STR", ERROR, "Module not yet built (Standing proposed or accepted) has no landing marked adds or changes in a Deliverable entry of the Allocation section"),
    "STR-004": ("STR", WARNING, "A structure check was not made: its section is absent, no landing can be read from its entries, or a Module's Standing cannot be read"),
}

PRODUCT_STRUCTURE = "Product Structure"
ALLOCATION = "Allocation"
EXAMINATION = "Examination and Integrated Path"
STRUCTURE_SECTIONS = (PRODUCT_STRUCTURE, ALLOCATION, EXAMINATION)
UNBUILT_STANDINGS = ("proposed", "accepted")
STANDINGS = (*UNBUILT_STANDINGS, "exists", "external", "retiring")

HEADING_RE = re.compile(r"^ {0,3}(#{1,6})[ \t]+(.*?)[ \t]*#*[ \t]*$")
BLOCKQUOTE_RE = re.compile(r"^\s*>")
LIST_ITEM_RE = re.compile(r"^(\s*)(?:[-*+]|\d+[.)])\s+(\S.*)?$")
TABLE_RULE_RE = re.compile(r"^[\s|:-]+$")
DELIVERABLE_ID_RE = re.compile(r"DEL-\d+-\d+")
MODULE_ID_RE = re.compile(r"MOD-\d+")
MARKS = ("defines", "adds", "changes", "removes")
MARK_RE = re.compile(r"\b(?:" + "|".join(MARKS) + r")\b", re.IGNORECASE)
# Module identifiers and marks, in the order an entry writes them.
LANDING_TOKEN_RE = re.compile(
    r"(?<![A-Za-z0-9_-])(?P<module>MOD-\d+)(?![A-Za-z0-9_]|-[A-Za-z0-9])"
    r"|\b(?P<mark>" + "|".join(MARKS) + r")\b",
    re.IGNORECASE,
)
# A Module and its mark stand together: at most six characters of punctuation
# (a closing backtick, a colon, a cell border) may come between them, and no
# comma, which separates one landing or one listed Module from the next.
TIGHT_GAP_RE = re.compile(r"[^A-Za-z0-9,\n]{0,6}")
# A grid cell that holds marks holds a list of them and nothing else.
MARK_LIST_RE = re.compile(
    r"[`*_\s]*(?:{m})(?:[`*_\s]*(?:,|&|\+|/|and\b)?[`*_\s]*(?:{m}))*[`*_\s]*".format(m="|".join(MARKS)),
    re.IGNORECASE,
)
# Modules, or marks, that share one mark, or one Module: "MOD-01, MOD-02 changes".
LIST_GAP_RE = re.compile(r"[`*_\s]*(?:,|&|\+|/|and)[`*_\s]*", re.IGNORECASE)
OPEN_RE = re.compile(r"[`*_{(\[\s]*")
CLOSE_RE = re.compile(r"[`*_})\]]*")
SPAN_JOIN_RE = re.compile(r"\s*(?:[–—-]|through\b|to\b)\s*", re.IGNORECASE)
ID_SEPARATOR_RE = re.compile(r"\s*(?:,|;|\+|&|/|and\b)\s*", re.IGNORECASE)
# What may follow the identifiers that open a list item, so that the item is
# an entry for them and not a sentence about them.
LABEL_END_RE = re.compile(r"[`*_})\]\s]*(?:\([^()\n]*\)[`*_\s]*)?(?:$|[:—–|=]|-(?:\s|$))")


class OperationalError(Exception):
    """Input could not be read or the invocation is unusable."""


def split_list(value: str | None) -> list[str]:
    """Split a semicolon- or comma-delimited register cell into tokens."""
    return [token.strip() for token in re.split(r"[;,]", value or "") if token.strip()]


def read_register(path: Path) -> list[dict[str, str]]:
    try:
        with path.open(newline="", encoding="utf-8-sig") as handle:
            return [
                {(k or "").strip().lstrip("﻿"): (v or "") for k, v in row.items()}
                for row in csv.DictReader(handle)
            ]
    except FileNotFoundError as exc:
        raise OperationalError(f"register not found: {path}") from exc
    except (csv.Error, UnicodeDecodeError) as exc:
        raise OperationalError(f"register unreadable: {path}: {exc}") from exc
    except OSError as exc:
        # PermissionError, IsADirectoryError, and every other OS-level failure
        # are operational (exit 2), not register findings (exit 1).
        raise OperationalError(f"register unreadable: {path}: {exc}") from exc


def heading_key(text: str) -> str:
    """A heading's text without emphasis, a leading number or a closing colon."""
    text = re.sub(r"[`*_]", "", text)
    text = re.sub(r"^\s*§?\s*\d+(?:\.\d+)*[.):]?\s+", "", text).replace("&", " and ")
    return re.sub(r"\s+", " ", text).strip().rstrip(":.").strip().casefold()


def read_section(text: str, title: str) -> list[tuple[int, str]] | None:
    """Numbered lines of every section headed `title`, or None when none exists.

    A heading matches at any level, whatever number leads it; its section runs
    to the next heading of the same or a higher level. A matching heading
    inside a section already taken adds nothing. Headings in fenced code are
    not headings.
    """
    lines = text.splitlines()
    headings: list[tuple[int, int, str]] = []
    for index, (line, fenced) in enumerate(zip(lines, fenced_code_lines(lines))):
        match = None if fenced else HEADING_RE.match(line)
        if match:
            headings.append((index, len(match.group(1)), heading_key(match.group(2))))
    wanted = heading_key(title)
    taken: list[tuple[int, str]] = []
    found = False
    covered_until = -1
    for position, (index, level, key) in enumerate(headings):
        if key != wanted or index < covered_until:
            continue
        found = True
        end = next((later for later, later_level, _ in headings[position + 1:]
                    if later_level <= level), len(lines))
        taken.extend((number + 1, lines[number]) for number in range(index + 1, end))
        covered_until = end
    return taken if found else None


def resolve_main_document(decomposition: Path, main_document: Path | None) -> Path:
    """The main decomposition document: the one given, or the single candidate."""
    if main_document is not None:
        if not Path(main_document).is_file():
            raise OperationalError(f"--main-document is not a file: {main_document}")
        return Path(main_document)
    candidates = []
    for path in sorted(decomposition.glob("*.md")) if decomposition.is_dir() else []:
        if path.is_file() and any(
            read_section(read_document(path), title) is not None for title in STRUCTURE_SECTIONS
        ):
            candidates.append(path)
    if len(candidates) != 1:
        raise OperationalError(
            f"main decomposition document not resolved: {len(candidates)} Markdown file(s) in "
            f"{decomposition} hold a Product Structure, Allocation or Examination and "
            f"Integrated Path heading; name it with --main-document"
        )
    return candidates[0]


def read_document(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeDecodeError) as exc:
        raise OperationalError(f"document unreadable: {path}: {exc}") from exc


def table_cells(line: str) -> list[str]:
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|") and not stripped.endswith("\\|"):
        stripped = stripped[:-1]
    return [cell.strip() for cell in re.split(r"(?<!\\)\|", stripped)]


def whole_identifier(pattern: re.Pattern[str], text: str, position: int) -> tuple[str, int] | None:
    """The identifier at `position` when it is a whole token: not `DEL-01-01-legacy`."""
    match = pattern.match(text, position)
    if not match:
        return None
    rest = text[match.end():]
    if re.match(r"[A-Za-z0-9_]", rest):
        return None
    if re.match(r"-[A-Za-z0-9]", rest) and not re.match(r"-[`*_]*DEL-\d+-\d+", rest):
        return None
    return match.group(0), match.end()


def leading_deliverables(text: str) -> tuple[list[str], int]:
    """The DeliverableIDs that open `text`, and where they end.

    Reads a shared entry ("DEL-01-01, DEL-01-02", "DEL-02-01 + DEL-04-03") and
    a span within one Package ("DEL-01-01–DEL-01-03", "through"), which names
    its members. Reading stops at the first thing that is not a whole
    identifier, so nothing later in the text is taken.
    """
    named: list[str] = []
    position = OPEN_RE.match(text).end()
    end = 0
    while True:
        first = whole_identifier(DELIVERABLE_ID_RE, text, position)
        if first is None:
            break
        identifier, end = first[0], CLOSE_RE.match(text, first[1]).end()
        named.append(identifier)
        join = SPAN_JOIN_RE.match(text, end)
        last = whole_identifier(DELIVERABLE_ID_RE, text, OPEN_RE.match(text, join.end()).end()) if join else None
        if last is not None:
            end = CLOSE_RE.match(text, last[1]).end()
            named.append(last[0])
            _, package, low = identifier.split("-")
            _, end_package, high = last[0].split("-")
            if package == end_package and 0 < int(high) - int(low) < 100:
                named.extend(f"DEL-{package}-{str(number).zfill(len(low))}"
                             for number in range(int(low) + 1, int(high)))
        separator = ID_SEPARATOR_RE.match(text, end)
        if not separator:
            break
        position = OPEN_RE.match(text, separator.end()).end()
    return named, end


def read_blocks(section: list[tuple[int, str]]) -> tuple[list[dict], list[dict]]:
    """The table rows and list items of a section.

    A row is {line, cells, header}; `header` is its table's header cells, or
    None for a table with no rule line. An item is {line, indent, text, group}:
    `text` is the item with its wrapped lines, and items of one list share a
    `group`. Headings, fenced code, blockquotes and running prose are not read.
    """
    rows: list[dict] = []
    items: list[dict] = []
    table: list[dict] | None = None
    item: dict | None = None
    blank = False
    group = 0
    for (number, line), fenced in zip(section, fenced_code_lines(line for _, line in section)):
        if fenced:
            table = item = None
            group += 1
            continue
        if BLOCKQUOTE_RE.match(line):
            continue
        if not line.strip():
            blank = True
            table = None
            continue
        was_blank, blank = blank, False
        if HEADING_RE.match(line):
            table = item = None
            group += 1
            continue
        if line.lstrip().startswith("|"):
            item = None
            group += 1
            cells = table_cells(line)
            if TABLE_RULE_RE.match(line):
                if table is not None and len(table) == 1:
                    # The row above a rule line is the header, not an entry.
                    table[0]["header"] = table[0]["cells"]
                    rows.remove(table[0])
                continue
            row = {"line": number, "cells": cells,
                   "header": table[0]["header"] if table else None}
            if table is None:
                table = []
            table.append(row)
            rows.append(row)
            continue
        table = None
        marker = LIST_ITEM_RE.match(line)
        if marker:
            item = {"line": number, "indent": len(marker.group(1).expandtabs(4)),
                    "text": marker.group(2) or "", "group": group}
            items.append(item)
            continue
        indent = len(line.expandtabs(4)) - len(line.expandtabs(4).lstrip())
        if item is not None and (not was_blank or indent > item["indent"]):
            item["text"] += "\n" + line.strip()
            continue
        item = None  # running prose ends the list
        group += 1
    return rows, items


def read_entries(section: list[tuple[int, str]]) -> list[dict]:
    """The per-Deliverable entries of a section: {line, ids, segments, grid}.

    An entry is a table row whose first cell opens with DeliverableIDs, or a
    list item that opens with them as its label. `segments` hold what the entry
    says, for reading landings: the row's other cells, or the item's text and
    that of the items nested under it. `grid` holds (ModuleID, cell) for the
    cells that stand under a header cell naming a Module.
    """
    rows, items = read_blocks(section)
    entries: list[dict] = []
    for row in rows:
        ids, _ = leading_deliverables(row["cells"][0]) if row["cells"] else ([], 0)
        if not ids:
            continue
        grid, plain = [], []
        for index, cell in enumerate(row["cells"][1:], 1):
            header = row["header"][index] if row["header"] and index < len(row["header"]) else ""
            module = whole_identifier(MODULE_ID_RE, header, OPEN_RE.match(header).end())
            if module:
                grid.append((module[0].upper(), cell))
            else:
                plain.append(cell)
        entries.append({"line": row["line"], "ids": ids, "segments": [" | ".join(plain)], "grid": grid})
    for index, item in enumerate(items):
        ids, end = leading_deliverables(item["text"])
        if not ids or not LABEL_END_RE.match(item["text"], end):
            continue
        segments = [item["text"][end:]]
        for nested in items[index + 1:]:
            if nested["group"] != item["group"] or nested["indent"] <= item["indent"]:
                break
            segments.append(nested["text"])
        entries.append({"line": item["line"], "ids": ids, "segments": segments, "grid": []})
    return sorted(entries, key=lambda entry: entry["line"])


def without_notes(text: str) -> str:
    """`text` with every parenthetical note removed; an unclosed one runs to the end."""
    kept: list[str] = []
    depth = 0
    for character in text:
        if character == "(":
            depth += 1
        elif character == ")" and depth:
            depth -= 1
        elif not depth:
            kept.append(character)
    return "".join(kept)


def landing_pieces(segment: str) -> list[str]:
    """The landings of a segment, each on its own.

    Notes in parentheses are dropped first, so nothing in one is a Module or a
    mark. The rest divides at semicolons and line ends, and at commas where
    every part then holds both a Module and a mark; otherwise a comma lists
    Modules that share a mark ("MOD-01, MOD-02 changes").
    """
    pieces: list[str] = []
    for part in re.split(r"[;\n]", without_notes(segment)):
        landings = part.split(",")
        whole = all(
            {"module", "mark"} <= {token.lastgroup for token in LANDING_TOKEN_RE.finditer(landing)}
            for landing in landings
        )
        pieces.extend(landings if whole else [part])
    return pieces


def read_landings(entry: dict) -> list[tuple[str, str]]:
    """(ModuleID, mark) for each landing an entry states in a recognised form.

    Three forms are read: the Module then its mark ("MOD-02 changes"), the mark
    then its Module ("changes MOD-02"), and a grid cell holding a list of marks
    under a header cell that names the Module. Each landing is read on its own,
    in the direction its first Module or mark sets, so that in
    "MOD-01 changes; adds MOD-02" neither is read for the other. Several
    Modules may share a mark ("MOD-01, MOD-02 changes", "changes MOD-01,
    MOD-02"). A note in parentheses is never a source of marks.
    """
    landings = [(module, mark) for module, cell in entry["grid"]
                if MARK_LIST_RE.fullmatch(without_notes(cell))
                for mark in MARK_RE.findall(without_notes(cell))]
    for piece in (piece for segment in entry["segments"] for piece in landing_pieces(segment)):
        tokens = list(LANDING_TOKEN_RE.finditer(piece))
        if not tokens:
            continue
        module_first = tokens[0].group("module") is not None
        lead = "module" if module_first else "mark"
        leaders: list[str] = []
        paired = False  # the current leaders already hold a follower
        previous = None
        for token in tokens:
            gap = piece[previous.end():token.start()] if previous is not None else ""
            after_leader = previous is not None and previous.group(lead) is not None
            if token.group(lead):
                shares = after_leader and not paired and LIST_GAP_RE.fullmatch(gap)
                leaders = [*leaders, token.group(lead)] if shares else [token.group(lead)]
                paired = False
            elif leaders and previous is not None and (
                (after_leader and TIGHT_GAP_RE.fullmatch(gap))
                or (not module_first and not after_leader and paired and LIST_GAP_RE.fullmatch(gap))
            ):
                follower = token.group(0)
                landings.extend((leader, follower) if module_first else (follower, leader)
                                for leader in leaders)
                paired = True
            else:
                leaders, paired = [], False
            previous = token
    return [(module.upper(), mark.lower()) for module, mark in landings]


def read_module_standings(section: list[tuple[int, str]]) -> list[tuple[str, int, str]]:
    """(ModuleID, line, Standing cell) for Module rows of tables with a Standing column."""
    found: list[tuple[str, int, str]] = []
    for row in read_blocks(section)[0]:
        names = [re.sub(r"[`*_]", "", cell).strip().casefold() for cell in row["header"] or []]
        if "standing" not in names or not row["cells"]:
            continue
        module = whole_identifier(MODULE_ID_RE, row["cells"][0], OPEN_RE.match(row["cells"][0]).end())
        if module:
            column = names.index("standing")
            found.append((module[0], row["line"], row["cells"][column] if column < len(row["cells"]) else ""))
    return found


class Finding:
    __slots__ = ("code", "family", "severity", "path", "line", "row_id", "row_class", "detail")

    def __init__(self, code, path, detail, line=None, row_id=None, row_class=None,
                 severity=None):
        family, default_severity, _ = CHECKS[code]
        self.code = code
        self.family = family
        self.severity = severity or default_severity
        self.path = path
        self.line = line
        self.row_id = row_id
        self.row_class = row_class
        self.detail = detail

    def as_dict(self) -> dict:
        return {
            "code": self.code,
            "family": self.family,
            "severity": self.severity,
            "path": self.path,
            "line": self.line,
            "row_id": self.row_id,
            "row_class": self.row_class,
            "detail": self.detail,
        }


def check_cross_register(
    deliverables: dict[str, dict[str, str]],
    ledger: list[dict[str, str]],
    context_qa: list[dict[str, str]] | None,
    paths: dict[str, str],
    findings: list[Finding],
) -> None:
    """XRG family — the companion registers against each other."""
    known_packages = {
        (record.get("PackageID") or "").strip()
        for record in deliverables.values()
        if (record.get("PackageID") or "").strip()
    }
    for item in ledger:
        item_id = (item.get("ScopeItemID") or "").strip()
        status = (item.get("InOutStatus") or "").strip().upper()
        linked = split_list(item.get("DeliverableIDs"))
        objectives = split_list(item.get("ObjectiveIDs"))
        ledger_pkg = (item.get("PackageID") or "").strip()

        if status == "IN" and not linked:
            findings.append(
                Finding("XRG-006", paths["ledger"],
                        f"IN-scope item {item_id} has no covering deliverable", row_id=item_id)
            )
        if status and status != "IN" and linked:
            findings.append(
                Finding("XRG-007", paths["ledger"],
                        f"{status} item {item_id} names deliverables {', '.join(linked)}",
                        row_id=item_id)
            )
        # Package home (D-GOV-48): every scope item, IN, OUT or TBD, has exactly
        # one Package. Only IN items map to Deliverables; an OUT or TBD item's
        # home is for accountability and traceability. A missing home is an
        # error on an IN item and a warning on an OUT or TBD item, since
        # decompositions adopted under D-GOV-47 left those blank. Checked only
        # when the ledger carries a PackageID column.
        if "PackageID" in item and not ledger_pkg:
            if status == "IN":
                findings.append(
                    Finding("XRG-011", paths["ledger"],
                            f"IN-scope item {item_id} has no PackageID", row_id=item_id)
                )
            elif status in ("OUT", "TBD"):
                findings.append(
                    Finding("XRG-013", paths["ledger"],
                            f"{status} item {item_id} has no PackageID; give it one "
                            f"Package home", row_id=item_id)
                )
        homes = split_list(ledger_pkg)
        if len(homes) > 1:
            findings.append(
                Finding("XRG-014", paths["ledger"],
                        f"{item_id} names {len(homes)} Packages ({', '.join(homes)}); "
                        f"give it exactly one Package home", row_id=item_id)
            )
        for home in homes:
            if known_packages and home not in known_packages:
                findings.append(
                    Finding("XRG-015", paths["ledger"],
                            f"{item_id} names Package {home!r}, which no deliverable in "
                            f"{paths['deliverables']} belongs to", row_id=item_id)
                )

        linked_packages: list[str] = []
        for deliverable_id in linked:
            record = deliverables.get(deliverable_id)
            if record is None:
                findings.append(
                    Finding("XRG-001", paths["ledger"],
                            f"{item_id} names deliverable {deliverable_id!r}, absent from "
                            f"{paths['deliverables']}", row_id=item_id)
                )
                continue
            covers = split_list(record.get("CoversScopeItems"))
            if item_id not in covers:
                findings.append(
                    Finding("XRG-003", paths["ledger"],
                            f"{item_id} names {deliverable_id}, but that deliverable's "
                            f"CoversScopeItems does not name {item_id}", row_id=item_id)
                )
            record_pkg = (record.get("PackageID") or "").strip()
            if record_pkg:
                linked_packages.append(record_pkg)
            supports = split_list(record.get("SupportsObjectives"))
            for objective in objectives:
                if objective not in supports:
                    findings.append(
                        Finding("XRG-005", paths["ledger"],
                                f"{item_id} maps to {objective}, but covering deliverable "
                                f"{deliverable_id} does not support it", row_id=item_id)
                    )
        # Home versus linked deliverables (D-GOV-48; management manual v7:
        # "Several Deliverables may contribute to an included obligation,
        # including supporting contributions from another Package"). A linked
        # deliverable in another Package is a supporting contribution, not a
        # defect. Warn once per item only when the home Package holds none of
        # the item's linked deliverables. With several homes, XRG-014 already
        # reports the item, so only a single home is compared.
        if len(homes) == 1 and linked_packages and homes[0] not in linked_packages:
            findings.append(
                Finding("XRG-004", paths["ledger"],
                        f"{item_id} declares home PackageID {homes[0]!r}, but none of its "
                        f"linked deliverables is in that Package (they are in "
                        f"{', '.join(sorted(set(linked_packages)))})", row_id=item_id)
            )

    ledger_index = {(row.get("ScopeItemID") or "").strip(): row for row in ledger}
    for deliverable_id, record in deliverables.items():
        if not (record.get("PhaseHint") or "").strip():
            findings.append(
                Finding("XRG-008", paths["deliverables"],
                        f"{deliverable_id} has a blank PhaseHint", row_id=deliverable_id)
            )
        for item_id in split_list(record.get("CoversScopeItems")):
            item = ledger_index.get(item_id)
            if item is None:
                findings.append(
                    Finding("XRG-002", paths["deliverables"],
                            f"{deliverable_id} covers {item_id!r}, absent from {paths['ledger']}",
                            row_id=deliverable_id)
                )
            elif deliverable_id not in split_list(item.get("DeliverableIDs")):
                findings.append(
                    Finding("XRG-003", paths["deliverables"],
                            f"{deliverable_id} covers {item_id}, but that ledger row's "
                            f"DeliverableIDs does not name {deliverable_id}", row_id=deliverable_id)
                )

    if context_qa is None:
        return
    qa_index = {(row.get("DeliverableID") or "").strip(): row for row in context_qa}
    for missing in sorted(set(deliverables) - set(qa_index)):
        findings.append(
            Finding("XRG-009", paths["context_qa"],
                    f"{missing} is in {paths['deliverables']} but has no ContextBudgetQA row",
                    row_id=missing)
        )
    for extra in sorted(set(qa_index) - set(deliverables)):
        findings.append(
            Finding("XRG-009", paths["context_qa"],
                    f"{extra} has a ContextBudgetQA row but is not in {paths['deliverables']}",
                    row_id=extra)
        )
    for deliverable_id in sorted(set(deliverables) & set(qa_index)):
        declared = (deliverables[deliverable_id].get("ContextEnvelope") or "").strip()
        measured = (qa_index[deliverable_id].get("ContextEnvelope") or "").strip()
        if declared != measured:
            findings.append(
                Finding("XRG-010", paths["context_qa"],
                        f"{deliverable_id} ContextEnvelope {measured!r} vs "
                        f"{paths['deliverables']} {declared!r}", row_id=deliverable_id)
            )


def check_structure(
    deliverable_ids: list[str] | None,
    document: str,
    path: str,
    findings: list[Finding],
    coverage: dict,
) -> None:
    """STR family — the main document's structure sections against the register."""
    product_structure = read_section(document, PRODUCT_STRUCTURE)
    allocation = read_section(document, ALLOCATION)
    examination = read_section(document, EXAMINATION)

    def not_made(check: str, reason: str, line: int | None = None, row_id: str | None = None) -> None:
        findings.append(Finding("STR-004", path, f"{check} was not made: {reason}",
                                line=line, row_id=row_id))

    for code, key, title, section in (("STR-001", "allocation", ALLOCATION, allocation),
                                      ("STR-002", "examination", EXAMINATION, examination)):
        coverage[key] = None
        if deliverable_ids is None:
            not_made(code, "Deliverables.csv is absent from the register folder")
            continue
        if section is None:
            not_made(code, f"the main document has no {title} section")
            continue
        lines = {identifier: [] for identifier in deliverable_ids}
        for entry in read_entries(section):
            for identifier in entry["ids"]:
                if identifier in lines:
                    lines[identifier].append(entry["line"])
        coverage[key] = lines
        for deliverable_id, locations in lines.items():
            if not locations:
                findings.append(
                    Finding(code, path, f"{deliverable_id} has no entry in the {title} section",
                            row_id=deliverable_id)
                )

    if product_structure is None or allocation is None:
        absent = [title for title, section in ((PRODUCT_STRUCTURE, product_structure),
                                               (ALLOCATION, allocation)) if section is None]
        not_made("STR-003", f"the main document has no {' or '.join(absent)} section")
        return
    modules = read_module_standings(product_structure)
    if not modules:
        not_made("STR-003", "the Product Structure section has no table whose rows open with "
                            "a MOD-NN identifier and which has a Standing column")
        return
    entries = read_entries(allocation)
    landings = [landing for entry in entries for landing in read_landings(entry)]
    if not landings:
        not_made("STR-003", "the Allocation section has no entry for a Deliverable" if not entries else
                 f"no landing could be read in a recognised form from the {len(entries)} "
                 f"Deliverable entr{'y' if len(entries) == 1 else 'ies'} of the Allocation section")
        return
    built_by = {module for module, mark in landings if mark in ("adds", "changes")}
    seen: set[str] = set()
    for module, line, cell in modules:
        if module in seen:
            continue
        seen.add(module)
        word = re.match(r"[a-z]+", re.sub(r"[`*_]", "", cell).strip().lower())
        standing = word.group(0) if word else ""
        if standing not in STANDINGS:
            not_made("STR-003", f"the Standing of {module} cannot be read ({cell!r})",
                     line=line, row_id=module)
        elif standing in UNBUILT_STANDINGS and module.upper() not in built_by:
            findings.append(
                Finding("STR-003", path,
                        f"{module} is {standing} and no Deliverable entry of the Allocation "
                        f"section marks it adds or changes", line=line, row_id=module)
            )


def run(
    execution_root: Path,
    families: tuple[str, ...] = DEFAULT_FAMILIES,
    registers_dir: Path | None = None,
    main_document: Path | None = None,
) -> dict:
    """Check only the decomposition's own files; never discover dependency files."""
    if not families or any(family not in FAMILIES for family in families):
        raise OperationalError("only the XRG and STR decomposition families are supported")
    execution_root = Path(execution_root)
    if not execution_root.is_dir():
        raise OperationalError(f"EXECUTION_ROOT is not a directory: {execution_root}")
    if registers_dir is not None and not Path(registers_dir).is_dir():
        raise OperationalError(f"--registers-dir is not a directory: {registers_dir}")
    decomposition = Path(registers_dir) if registers_dir is not None else execution_root / "_Decomposition"
    deliverables_path = decomposition / "Deliverables.csv"
    ledger_path = decomposition / "ScopeLedger.csv"
    context_qa_path = decomposition / "ContextBudgetQA.csv"
    deliverables = {
        (row.get("DeliverableID") or "").strip(): row
        for row in read_register(deliverables_path)
        if (row.get("DeliverableID") or "").strip()
    } if deliverables_path.is_file() else {}
    findings: list[Finding] = []
    skipped: list[str] = []
    ledger = None
    if "XRG" in families:
        if deliverables_path.is_file() and ledger_path.is_file():
            context_qa = read_register(context_qa_path) if context_qa_path.is_file() else None
            if context_qa is None:
                skipped.append("XRG ContextBudgetQA checks (ContextBudgetQA.csv absent)")
            ledger = read_register(ledger_path)
            check_cross_register(
                deliverables, ledger, context_qa,
                {"deliverables": os.path.relpath(deliverables_path, execution_root),
                 "ledger": os.path.relpath(ledger_path, execution_root),
                 "context_qa": os.path.relpath(context_qa_path, execution_root)},
                findings,
            )
        else:
            skipped.append("XRG family (Deliverables.csv and/or ScopeLedger.csv absent)")
    structure = {}
    if "STR" in families:
        document_path = resolve_main_document(decomposition, main_document)
        structure["main_document"] = str(document_path)
        # The XRG-only report has a fixed interface. The structure comparison
        # exposes the rows it used, including the ledger when XRG ran too.
        ids = list(deliverables) if deliverables_path.is_file() else None
        coverage = {"register_ids": ids}
        if "XRG" in families:
            coverage["scope_item_ids"] = ([(row.get("ScopeItemID") or "").strip() for row in ledger]
                                          if ledger is not None else None)
        structure["coverage"] = coverage
        check_structure(
            ids,
            read_document(document_path),
            os.path.relpath(document_path, execution_root),
            findings,
            coverage,
        )
    by_code: dict[str, int] = {}
    for finding in findings:
        by_code[finding.code] = by_code.get(finding.code, 0) + 1
    return {
        "tool": "validate_decomposition_registers.py",
        "execution_root": str(execution_root), "registers_dir": str(decomposition),
        **structure,
        "families": list(families), "deliverables_declared": len(deliverables),
        "findings_by_code": dict(sorted(by_code.items())),
        "error_count": sum(f.severity == ERROR for f in findings),
        "warning_count": sum(f.severity == WARNING for f in findings),
        "skipped": skipped, "findings": [finding.as_dict() for finding in findings],
    }

def print_report(report: dict, max_per_code: int) -> None:
    print(f"Register validation — {report['execution_root']}")
    print(f"  Families: {', '.join(report['families'])}")
    if "main_document" in report:
        print(f"  Main document: {report['main_document']}")
    print(f"  Deliverables declared: {report['deliverables_declared']}")
    for note in report["skipped"]:
        print(f"  SKIPPED: {note}")

    if "coverage" in report:
        coverage = report["coverage"]
        print(f"\nRegister coverage — {report['registers_dir']}")
        ids = coverage["register_ids"]
        print("  Deliverables.csv — " + ("absent" if ids is None else ", ".join(ids) or "no IDs"))
        if "scope_item_ids" in coverage:
            items = coverage["scope_item_ids"]
            print("  ScopeLedger.csv — " + ("SKIPPED" if items is None else ", ".join(items) or "no IDs"))
        for key, title in (("allocation", ALLOCATION), ("examination", EXAMINATION)):
            lines = coverage[key]
            if lines is None:
                print(f"  {title} — SKIPPED")
                continue
            entries = [f"{identifier} ({', '.join(map(str, numbers)) or 'missing'})"
                       for identifier, numbers in lines.items()]
            print(f"  {title} (lines) — " + (", ".join(entries) or "no IDs to compare"))

    if report["findings"]:
        print("\nFindings")
        shown: dict[str, int] = {}
        for finding in report["findings"]:
            code = finding["code"]
            shown[code] = shown.get(code, 0) + 1
            if shown[code] > max_per_code:
                continue
            locator = finding["path"]
            if finding["line"] is not None:
                locator += f":{finding['line']}"
            ident = f" [{finding['row_id']}]" if finding["row_id"] else ""
            print(f"  {finding['severity']} {code} {locator}{ident} — {finding['detail']}")
        for code, count in sorted(report["findings_by_code"].items()):
            if count > max_per_code:
                print(f"  ... {code}: {count - max_per_code} further occurrence(s) suppressed "
                      f"(--max-per-code {max_per_code}; full list in --json)")

    print("\nSummary by check code")
    if report["findings_by_code"]:
        for code, count in sorted(report["findings_by_code"].items()):
            severity = CHECKS[code][1]
            print(f"  {severity:<7} {code}  {count:>5}  {CHECKS[code][2]}")
    else:
        print("  (none)")
    print(f"\n  ERROR findings:   {report['error_count']}")
    print(f"  WARNING findings: {report['warning_count']}")


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("execution_root", nargs="?", help="Project execution root")
    parser.add_argument("--json", dest="json_out", help="Write the full report as JSON")
    parser.add_argument("--families", default="XRG",
                        help="Comma-separated families: XRG (registers; the default) and STR "
                             "(structure sections of the main document)")
    parser.add_argument("--registers-dir", help="Companion register folder (default: EXECUTION_ROOT/_Decomposition)")
    parser.add_argument("--main-document",
                        help="Main decomposition document, read by STR (default: the one Markdown "
                             "file in the register folder holding a structure section heading)")
    parser.add_argument("--strict", action="store_true", help="Exit 1 on warnings as well as errors")
    parser.add_argument("--max-per-code", type=int, default=20, help="Human-readable finding cap per code")
    parser.add_argument("--list-checks", action="store_true", help="Print the check catalogue and exit")
    return parser.parse_args(argv)

def main(argv: list[str]) -> int:
    args = parse_args(argv)

    if args.list_checks:
        # Lists the selected families; with none recognised, the default.
        listed = [f.strip().upper() for f in args.families.split(",") if f.strip().upper() in FAMILIES]
        print(f"{'code':<10}{'family':<8}{'severity':<9}description")
        for code, (family, severity, description) in CHECKS.items():
            if family in (listed or DEFAULT_FAMILIES):
                print(f"{code:<10}{family:<8}{severity:<9}{description}")
        return 0

    if not args.execution_root:
        print("ERROR: EXECUTION_ROOT is required (or use --list-checks)", file=sys.stderr)
        return 2

    families = tuple(f.strip().upper() for f in args.families.split(",") if f.strip())
    unknown = [f for f in families if f not in FAMILIES]
    if unknown:
        print(f"ERROR: unknown family/families: {', '.join(unknown)}", file=sys.stderr)
        return 2

    try:
        report = run(
            Path(args.execution_root),
            families=families,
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
            # With XRG alone, what the tool did before the STR family stays
            # as it was: the error is not handled here.
            if "STR" not in families:
                raise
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
