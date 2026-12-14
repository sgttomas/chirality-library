"""Synthetic read-only XRG decomposition checks; no live project corpus."""
from __future__ import annotations

import csv
import json
import subprocess
import sys
from pathlib import Path

import pytest

VALIDATION_DIR = Path(__file__).resolve().parent
import validate_decomposition_registers as vdr

TOOL = VALIDATION_DIR / "validate_decomposition_registers.py"

DELIVERABLE_COLUMNS = [
    "DeliverableID", "PackageID", "Name", "Description", "Type", "ResponsibleParty",
    "AnticipatedArtifacts", "CoversScopeItems", "SupportsObjectives",
    "ContextEnvelope", "ContextEnvelopeNotes", "PhaseHint",
]
LEDGER_COLUMNS = [
    "ScopeItemID", "InOutStatus", "ScopeItemStatement", "SourceRef", "PackageID",
    "DeliverableIDs", "ObjectiveIDs", "DecisionRef", "OpenIssue", "Notes",
]
CONTEXT_QA_COLUMNS = [
    "DeliverableID", "PackageID", "ContextEnvelope", "Risk", "RecommendedAction", "Notes",
]


# --------------------------------------------------------------------------
# Fixture construction


def write_csv(path: Path, columns: list[str], rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)



def build_workspace(
    root: Path,
    deliverables: list[dict[str, str]] | None = None,
    ledger: list[dict[str, str]] | None = None,
    context_qa: list[dict[str, str]] | None = None,
) -> Path:
    """Build a minimal, internally consistent two-deliverable execution root."""
    execution_root = root / "execution"
    decomposition = execution_root / "_Decomposition"

    deliverables = deliverables if deliverables is not None else [
        {
            "DeliverableID": "DEL-01-01", "PackageID": "PKG-01",
            "Name": "Record tier schema", "Description": "d", "Type": "CODE",
            "ResponsibleParty": "TBD", "AnticipatedArtifacts": "a",
            "CoversScopeItems": "SOW-001", "SupportsObjectives": "OBJ-001",
            "ContextEnvelope": "S", "ContextEnvelopeNotes": "", "PhaseHint": "P1",
        },
        {
            "DeliverableID": "DEL-02-01", "PackageID": "PKG-02",
            "Name": "Status parser", "Description": "d", "Type": "CODE",
            "ResponsibleParty": "TBD", "AnticipatedArtifacts": "a",
            "CoversScopeItems": "SOW-002", "SupportsObjectives": "OBJ-001",
            "ContextEnvelope": "M", "ContextEnvelopeNotes": "", "PhaseHint": "P1",
        },
    ]
    ledger = ledger if ledger is not None else [
        {
            "ScopeItemID": "SOW-001", "InOutStatus": "IN", "ScopeItemStatement": "s",
            "SourceRef": "§7.1", "PackageID": "PKG-01", "DeliverableIDs": "DEL-01-01",
            "ObjectiveIDs": "OBJ-001", "DecisionRef": "", "OpenIssue": "FALSE", "Notes": "",
        },
        {
            "ScopeItemID": "SOW-002", "InOutStatus": "IN", "ScopeItemStatement": "s",
            "SourceRef": "§7.2", "PackageID": "PKG-02", "DeliverableIDs": "DEL-02-01",
            "ObjectiveIDs": "OBJ-001", "DecisionRef": "", "OpenIssue": "FALSE", "Notes": "",
        },
    ]
    context_qa = context_qa if context_qa is not None else [
        {"DeliverableID": "DEL-01-01", "PackageID": "PKG-01", "ContextEnvelope": "S",
         "Risk": "LOW", "RecommendedAction": "None", "Notes": ""},
        {"DeliverableID": "DEL-02-01", "PackageID": "PKG-02", "ContextEnvelope": "M",
         "Risk": "LOW", "RecommendedAction": "None", "Notes": ""},
    ]

    write_csv(decomposition / "Deliverables.csv", DELIVERABLE_COLUMNS, deliverables)
    write_csv(decomposition / "ScopeLedger.csv", LEDGER_COLUMNS, ledger)
    write_csv(decomposition / "ContextBudgetQA.csv", CONTEXT_QA_COLUMNS, context_qa)

    return execution_root



def codes(report: dict) -> dict[str, int]:
    return report["findings_by_code"]



def ids_for(report: dict, code: str) -> list[str]:
    return [f["row_id"] for f in report["findings"] if f["code"] == code]



def test_non_reciprocal_scope_coverage_is_reported_from_both_sides(tmp_path: Path) -> None:
    execution_root = build_workspace(tmp_path)
    ledger_path = execution_root / "_Decomposition" / "ScopeLedger.csv"
    rows = list(csv.DictReader(ledger_path.open(encoding="utf-8-sig")))
    rows[0]["DeliverableIDs"] = "DEL-02-01"  # SOW-001 now points at the wrong deliverable
    write_csv(ledger_path, LEDGER_COLUMNS, rows)

    report = vdr.run(execution_root, families=("XRG",))

    assert codes(report)["XRG-003"] == 2  # once from the ledger, once from Deliverables
    assert codes(report)["XRG-004"] == 1  # home PKG-01 holds none of SOW-001's deliverables



def test_unknown_ids_objectives_and_context_budget_drift(tmp_path: Path) -> None:
    execution_root = build_workspace(tmp_path)
    decomposition = execution_root / "_Decomposition"

    ledger = list(csv.DictReader((decomposition / "ScopeLedger.csv").open(encoding="utf-8-sig")))
    ledger[0]["DeliverableIDs"] = "DEL-09-09"       # XRG-001
    ledger[1]["ObjectiveIDs"] = "OBJ-001;OBJ-007"   # XRG-005
    ledger.append({
        "ScopeItemID": "SOW-003", "InOutStatus": "IN", "ScopeItemStatement": "s",
        "SourceRef": "§7.3", "PackageID": "PKG-01", "DeliverableIDs": "",
        "ObjectiveIDs": "OBJ-001", "DecisionRef": "", "OpenIssue": "FALSE", "Notes": "",
    })                                              # XRG-006
    ledger.append({
        "ScopeItemID": "SOW-004", "InOutStatus": "OUT", "ScopeItemStatement": "s",
        "SourceRef": "§7.4", "PackageID": "PKG-01", "DeliverableIDs": "DEL-01-01",
        "ObjectiveIDs": "", "DecisionRef": "", "OpenIssue": "FALSE", "Notes": "",
    })                                              # XRG-007
    write_csv(decomposition / "ScopeLedger.csv", LEDGER_COLUMNS, ledger)

    deliverables = list(csv.DictReader((decomposition / "Deliverables.csv").open(encoding="utf-8-sig")))
    deliverables[0]["CoversScopeItems"] = "SOW-001;SOW-999"  # XRG-002
    deliverables[1]["PhaseHint"] = ""                        # XRG-008
    write_csv(decomposition / "Deliverables.csv", DELIVERABLE_COLUMNS, deliverables)

    context_qa = list(csv.DictReader((decomposition / "ContextBudgetQA.csv").open(encoding="utf-8-sig")))
    context_qa[0]["ContextEnvelope"] = "XL"                  # XRG-010
    context_qa.pop(1)                                        # XRG-009
    write_csv(decomposition / "ContextBudgetQA.csv", CONTEXT_QA_COLUMNS, context_qa)

    report = vdr.run(execution_root, families=("XRG",))
    found = codes(report)

    assert found["XRG-001"] == 1
    assert found["XRG-002"] == 1
    assert found["XRG-005"] == 1
    assert found["XRG-006"] == 1
    assert found["XRG-007"] == 1
    assert found["XRG-008"] == 1
    assert found["XRG-009"] == 1
    assert found["XRG-010"] == 1



def test_every_scope_item_has_a_package_home(tmp_path: Path) -> None:
    """D-GOV-48: every IN, OUT and TBD item has one Package; only IN items map to Deliverables.

    A missing home is XRG-011 (ERROR) on an IN item and XRG-013 (WARNING) on an
    OUT or TBD item. XRG-012 (D-GOV-47) is retired: an OUT or TBD item with a
    PackageID conforms.
    """
    execution_root = build_workspace(tmp_path)
    ledger_path = execution_root / "_Decomposition" / "ScopeLedger.csv"
    ledger = list(csv.DictReader(ledger_path.open(encoding="utf-8-sig")))
    blank = {"ScopeItemStatement": "s", "DeliverableIDs": "", "ObjectiveIDs": "",
             "DecisionRef": "", "OpenIssue": "FALSE", "Notes": ""}
    ledger.append({"ScopeItemID": "SOW-003", "InOutStatus": "OUT", "SourceRef": "§7.3",
                   "PackageID": "PKG-01", **blank})
    ledger.append({"ScopeItemID": "SOW-004", "InOutStatus": "TBD", "SourceRef": "§7.4",
                   "PackageID": "PKG-02", **blank})
    write_csv(ledger_path, LEDGER_COLUMNS, ledger)

    # OUT and TBD items with a Package home and no Deliverable mapping conform.
    assert vdr.run(execution_root, families=("XRG",))["findings"] == []

    ledger[0]["PackageID"] = ""  # IN item without a Package  -> XRG-011
    ledger[2]["PackageID"] = ""  # OUT item without a Package -> XRG-013
    ledger[3]["PackageID"] = ""  # TBD item without a Package -> XRG-013
    write_csv(ledger_path, LEDGER_COLUMNS, ledger)
    report = vdr.run(execution_root, families=("XRG",))

    assert codes(report) == {"XRG-011": 1, "XRG-013": 2}
    assert ids_for(report, "XRG-011") == ["SOW-001"]
    assert ids_for(report, "XRG-013") == ["SOW-003", "SOW-004"]
    assert report["error_count"] == 1  # XRG-013 is a WARNING
    assert "XRG-012" not in vdr.CHECKS  # retired by D-GOV-48, not reused



def test_package_home_is_exactly_one_known_package(tmp_path: Path) -> None:
    """D-GOV-48: a ledger item names exactly one Package, and that Package exists."""
    execution_root = build_workspace(tmp_path)
    ledger_path = execution_root / "_Decomposition" / "ScopeLedger.csv"
    ledger = list(csv.DictReader(ledger_path.open(encoding="utf-8-sig")))
    blank = {"ScopeItemStatement": "s", "DeliverableIDs": "", "ObjectiveIDs": "",
             "DecisionRef": "", "OpenIssue": "FALSE", "Notes": ""}
    ledger.append({"ScopeItemID": "SOW-003", "InOutStatus": "OUT", "SourceRef": "§7.3",
                   "PackageID": "PKG-99", **blank})
    ledger.append({"ScopeItemID": "SOW-004", "InOutStatus": "TBD", "SourceRef": "§7.4",
                   "PackageID": "PKG-01;PKG-02", **blank})
    write_csv(ledger_path, LEDGER_COLUMNS, ledger)
    report = vdr.run(execution_root, families=("XRG",))

    assert codes(report) == {"XRG-014": 1, "XRG-015": 1}
    assert ids_for(report, "XRG-014") == ["SOW-004"]
    assert ids_for(report, "XRG-015") == ["SOW-003"]



def test_single_home_is_compared_after_parsing(tmp_path: Path) -> None:
    """XRG-004 compares the parsed home, so a stray separator is not a mismatch."""
    execution_root = build_workspace(tmp_path)
    ledger_path = execution_root / "_Decomposition" / "ScopeLedger.csv"
    ledger = list(csv.DictReader(ledger_path.open(encoding="utf-8-sig")))
    ledger[0]["PackageID"] = "PKG-01; "
    write_csv(ledger_path, LEDGER_COLUMNS, ledger)
    assert "XRG-004" not in codes(vdr.run(execution_root, families=("XRG",)))

    ledger[0]["PackageID"] = "PKG-02;"
    write_csv(ledger_path, LEDGER_COLUMNS, ledger)
    assert codes(vdr.run(execution_root, families=("XRG",))).get("XRG-004") == 1



def test_supporting_deliverable_in_another_package_is_not_a_finding(tmp_path: Path) -> None:
    """XRG-004: a linked deliverable in another Package is a supporting contribution.

    Management manual v7: "Several Deliverables may contribute to an included
    obligation, including supporting contributions from another Package." No
    finding while the home Package holds at least one linked deliverable.
    """
    execution_root = build_workspace(tmp_path)
    decomposition = execution_root / "_Decomposition"
    ledger = list(csv.DictReader((decomposition / "ScopeLedger.csv").open(encoding="utf-8-sig")))
    ledger[0]["DeliverableIDs"] = "DEL-01-01;DEL-02-01"  # home PKG-01, support from PKG-02
    write_csv(decomposition / "ScopeLedger.csv", LEDGER_COLUMNS, ledger)
    deliverables = list(csv.DictReader((decomposition / "Deliverables.csv").open(encoding="utf-8-sig")))
    deliverables[1]["CoversScopeItems"] = "SOW-002;SOW-001"
    write_csv(decomposition / "Deliverables.csv", DELIVERABLE_COLUMNS, deliverables)

    report = vdr.run(execution_root, families=("XRG",))

    assert report["findings"] == []



def test_home_package_holding_no_linked_deliverable_is_a_warning(tmp_path: Path) -> None:
    """XRG-004 warns once per item when the home Package holds none of its deliverables."""
    execution_root = build_workspace(tmp_path)
    decomposition = execution_root / "_Decomposition"
    deliverables = list(csv.DictReader((decomposition / "Deliverables.csv").open(encoding="utf-8-sig")))
    deliverables.append({
        "DeliverableID": "DEL-02-02", "PackageID": "PKG-02",
        "Name": "Second parser", "Description": "d", "Type": "CODE",
        "ResponsibleParty": "TBD", "AnticipatedArtifacts": "a",
        "CoversScopeItems": "SOW-001", "SupportsObjectives": "OBJ-001",
        "ContextEnvelope": "S", "ContextEnvelopeNotes": "", "PhaseHint": "P1",
    })
    deliverables[1]["CoversScopeItems"] = "SOW-002;SOW-001"
    deliverables[0]["CoversScopeItems"] = ""
    write_csv(decomposition / "Deliverables.csv", DELIVERABLE_COLUMNS, deliverables)
    ledger = list(csv.DictReader((decomposition / "ScopeLedger.csv").open(encoding="utf-8-sig")))
    ledger[0]["DeliverableIDs"] = "DEL-02-01;DEL-02-02"  # home PKG-01 holds neither
    write_csv(decomposition / "ScopeLedger.csv", LEDGER_COLUMNS, ledger)
    context_qa = list(csv.DictReader((decomposition / "ContextBudgetQA.csv").open(encoding="utf-8-sig")))
    context_qa.append({"DeliverableID": "DEL-02-02", "PackageID": "PKG-02", "ContextEnvelope": "S",
                       "Risk": "LOW", "RecommendedAction": "None", "Notes": ""})
    write_csv(decomposition / "ContextBudgetQA.csv", CONTEXT_QA_COLUMNS, context_qa)

    report = vdr.run(execution_root, families=("XRG",))

    assert codes(report) == {"XRG-004": 1}  # one finding per item, not per link
    assert ids_for(report, "XRG-004") == ["SOW-001"]
    assert report["error_count"] == 0
    assert report["warning_count"] == 1
    assert vdr.CHECKS["XRG-004"][1] == vdr.WARNING



def test_xrg004_is_not_repeated_for_an_item_with_several_homes(tmp_path: Path) -> None:
    """With two homes, XRG-014 reports the item and XRG-004 stays silent."""
    execution_root = build_workspace(tmp_path)
    ledger_path = execution_root / "_Decomposition" / "ScopeLedger.csv"
    ledger = list(csv.DictReader(ledger_path.open(encoding="utf-8-sig")))
    ledger[0]["PackageID"] = "PKG-02;PKG-03"
    write_csv(ledger_path, LEDGER_COLUMNS, ledger)

    report = vdr.run(execution_root, families=("XRG",))

    assert "XRG-004" not in codes(report)
    assert codes(report)["XRG-014"] == 1



def test_registers_dir_reads_companion_registers_outside_decomposition(tmp_path: Path) -> None:
    """--registers-dir finds registers a project keeps outside _Decomposition/."""
    execution_root = build_workspace(tmp_path)
    registers = tmp_path / "docs" / "_Registers"
    registers.mkdir(parents=True)
    for name in ("Deliverables.csv", "ScopeLedger.csv", "ContextBudgetQA.csv"):
        (execution_root / "_Decomposition" / name).rename(registers / name)
    ledger = list(csv.DictReader((registers / "ScopeLedger.csv").open(encoding="utf-8-sig")))
    ledger[0]["PackageID"] = "PKG-01;PKG-02"  # XRG-014, visible only through the option
    write_csv(registers / "ScopeLedger.csv", LEDGER_COLUMNS, ledger)

    default = vdr.run(execution_root, families=("XRG",))
    assert default["skipped"] == ["XRG family (Deliverables.csv and/or ScopeLedger.csv absent)"]

    report = vdr.run(execution_root, families=("XRG",), registers_dir=registers)
    assert report["skipped"] == []
    assert codes(report) == {"XRG-014": 1}
    assert report["registers_dir"] == str(registers)

    cli = subprocess.run(
        [sys.executable, str(TOOL), str(execution_root), "--families", "XRG",
         "--registers-dir", str(registers)],
        capture_output=True, text=True,
    )
    assert cli.returncode == 1, cli.stdout + cli.stderr
    assert "XRG-014" in cli.stdout

    missing = subprocess.run(
        [sys.executable, str(TOOL), str(execution_root), "--registers-dir",
         str(tmp_path / "nope")],
        capture_output=True, text=True,
    )
    assert missing.returncode == 2



def test_unknown_package_check_needs_a_deliverable_package_column(tmp_path: Path) -> None:
    """XRG-015 is suppressed when Deliverables.csv carries no PackageID column."""
    execution_root = build_workspace(tmp_path)
    decomposition = execution_root / "_Decomposition"
    rows = list(csv.DictReader((decomposition / "Deliverables.csv").open(encoding="utf-8-sig")))
    columns = [c for c in DELIVERABLE_COLUMNS if c != "PackageID"]
    write_csv(decomposition / "Deliverables.csv", columns,
              [{k: v for k, v in row.items() if k != "PackageID"} for row in rows])

    assert "XRG-015" not in codes(vdr.run(execution_root, families=("XRG",)))



def test_package_home_checks_skip_a_ledger_without_a_package_column(tmp_path: Path) -> None:
    columns = [c for c in LEDGER_COLUMNS if c != "PackageID"]
    ledger = [
        {"ScopeItemID": "SOW-001", "InOutStatus": "IN", "ScopeItemStatement": "s",
         "SourceRef": "§7.1", "DeliverableIDs": "DEL-01-01", "ObjectiveIDs": "OBJ-001",
         "DecisionRef": "", "OpenIssue": "FALSE", "Notes": ""},
        {"ScopeItemID": "SOW-002", "InOutStatus": "IN", "ScopeItemStatement": "s",
         "SourceRef": "§7.2", "DeliverableIDs": "DEL-02-01", "ObjectiveIDs": "OBJ-001",
         "DecisionRef": "", "OpenIssue": "FALSE", "Notes": ""},
        {"ScopeItemID": "SOW-003", "InOutStatus": "OUT", "ScopeItemStatement": "s",
         "SourceRef": "§7.3", "DeliverableIDs": "", "ObjectiveIDs": "",
         "DecisionRef": "", "OpenIssue": "FALSE", "Notes": ""},
        {"ScopeItemID": "SOW-004", "InOutStatus": "TBD", "ScopeItemStatement": "s",
         "SourceRef": "§7.4", "DeliverableIDs": "", "ObjectiveIDs": "",
         "DecisionRef": "", "OpenIssue": "FALSE", "Notes": ""},
    ]
    execution_root = build_workspace(tmp_path)
    write_csv(execution_root / "_Decomposition" / "ScopeLedger.csv", columns, ledger)

    assert vdr.run(execution_root, families=("XRG",))["findings"] == []



def test_missing_companion_registers_are_skipped_not_errors(tmp_path: Path) -> None:
    execution_root = build_workspace(tmp_path)
    (execution_root / "_Decomposition" / "ScopeLedger.csv").unlink()

    report = vdr.run(execution_root, families=("XRG",))

    assert report["findings"] == []
    assert report["skipped"] == ["XRG family (Deliverables.csv and/or ScopeLedger.csv absent)"]


@pytest.mark.parametrize('phase', ['', '1_Working', '2_Checking', '3_Issued'])
def test_xrg_is_independent_of_locality_layout_and_dependency_storage(tmp_path, phase):
    execution_root = build_workspace(tmp_path)
    folder = execution_root/'PKG-01_Core'/phase/'DEL-01-01_Record_tier'
    folder.mkdir(parents=True)
    # Deliberately unusable dependency artifacts: XRG must not read any of them.
    (folder/'deliverable.yaml').write_text('invalid YAML for a different query: [\n')
    (folder/'Dependencies.csv').write_bytes(b'\xff\xfeinvalid historical bytes')
    (folder/'_DEPENDENCIES.md').write_text('retained original dependency notes')
    before = {path: path.read_bytes() for path in execution_root.rglob('*') if path.is_file()}
    report = vdr.run(execution_root)
    assert report['findings'] == []
    assert report['families'] == ['XRG']
    assert {path: path.read_bytes() for path in before} == before


def test_validator_preserves_sources_and_is_deterministic(tmp_path):
    execution_root = build_workspace(tmp_path)
    ledger_path = execution_root/'_Decomposition/ScopeLedger.csv'
    rows = list(csv.DictReader(ledger_path.open(encoding='utf-8-sig')))
    rows[0]['SourceRef'] = 'source version B, table 7: value 123.40 kg; case winter, pending acceptance'
    rows[0]['ObjectiveIDs'] = 'OBJ-001;OBJ-099'
    write_csv(ledger_path, LEDGER_COLUMNS, rows)
    before = {path: path.read_bytes() for path in execution_root.rglob('*.csv')}
    report = vdr.run(execution_root)
    assert report == vdr.run(execution_root)
    assert report['findings_by_code'] == {'XRG-005': 1}
    assert {path: path.read_bytes() for path in before} == before


def test_cli_exit_codes_json_strict_and_retained_check_catalogue(tmp_path):
    execution_root = build_workspace(tmp_path)
    report_path = tmp_path/'report.json'
    def cli(*args):
        return subprocess.run([sys.executable, str(TOOL), *map(str, args)], text=True, capture_output=True)
    clean = cli(execution_root, '--json', report_path)
    assert clean.returncode == 0, clean.stdout + clean.stderr
    assert json.loads(report_path.read_text())['findings'] == []
    ledger_path = execution_root/'_Decomposition/ScopeLedger.csv'
    rows = list(csv.DictReader(ledger_path.open(encoding='utf-8-sig')))
    rows[0]['ObjectiveIDs'] = 'OBJ-099'
    write_csv(ledger_path, LEDGER_COLUMNS, rows)
    assert cli(execution_root).returncode == 1
    rows[0]['ObjectiveIDs'] = 'OBJ-001'
    rows.append({'ScopeItemID': 'SOW-003', 'InOutStatus': 'OUT', 'PackageID': ''})
    write_csv(ledger_path, LEDGER_COLUMNS, rows)
    assert cli(execution_root).returncode == 0  # XRG-013 remains a warning.
    assert cli(execution_root, '--strict').returncode == 1
    assert cli(tmp_path/'absent').returncode == 2
    for removed_family in ('SCH', 'EVQ', 'DRB'):
        assert cli(execution_root, '--families', removed_family).returncode == 2
    listing = cli('--list-checks')
    assert listing.returncode == 0
    assert 'XRG-001' in listing.stdout and 'XRG-015' in listing.stdout
    assert 'EVQ-' not in listing.stdout and 'DRB-' not in listing.stdout


def test_operational_read_failures_are_not_scope_findings(tmp_path):
    directory = tmp_path/'register.csv'
    directory.mkdir()
    with pytest.raises(vdr.OperationalError, match='unreadable'):
        vdr.read_register(directory)
    source = tmp_path/'invalid.csv'
    source.write_bytes(b'\xff')
    with pytest.raises(vdr.OperationalError, match='unreadable'):
        vdr.read_register(source)


def test_extra_context_identity_and_optional_context_qa(tmp_path):
    execution_root = build_workspace(tmp_path)
    source = execution_root/'_Decomposition/ContextBudgetQA.csv'
    rows = list(csv.DictReader(source.open(encoding='utf-8-sig')))
    rows.append({'DeliverableID': 'DEL-99-99', 'ContextEnvelope': 'S'})
    write_csv(source, CONTEXT_QA_COLUMNS, rows)
    assert ids_for(vdr.run(execution_root), 'XRG-009') == ['DEL-99-99']
    source.unlink()
    report = vdr.run(execution_root)
    assert report['findings'] == []
    assert report['skipped'] == ['XRG ContextBudgetQA checks (ContextBudgetQA.csv absent)']


# --------------------------------------------------------------------------
# STR family — structure sections of the main decomposition document

MAIN_DOCUMENT = """\
# Example — Decomposition

## 11. Product Structure

| ModuleID | Name | StewardPackageID | Standing | Notes |
|---|---|---|---|---|
| MOD-01 | Store | PKG-01 | exists | |
| MOD-02 | Parser | PKG-02 | proposed | |
| MOD-03 | Engine | PKG-02 | external | |

**Recorded departures.**

| From | To | What |
|---|---|---|
| MOD-01 | MOD-02 | A table whose rows open with a Module and which has no Standing column |

## 12. Interface Register

| InterfaceID | ProviderModuleID | DefinedBy | Standing |
|---|---|---|---|
| IF-01 | MOD-02 | DEL-02-01 | proposed |

## 13. Allocation

| DeliverableID | Lands in |
|---|---|
| DEL-01-01 | MOD-01 changes (schema) |
| DEL-02-01 | MOD-02 adds (parser; defines IF-01) |

## 14. Examination and Integrated Path

| DeliverableID | Expected examination | Cheap |
|---|---|---|
| DEL-01-01 + DEL-02-01 | Shared check | yes |

## 15. Open Issues

DEL-09-09 is named here, outside the structure sections.
"""


def write_main(execution_root: Path, text: str = MAIN_DOCUMENT, name: str = "DECOMPOSITION.md") -> Path:
    path = execution_root / "_Decomposition" / name
    path.write_text(text, encoding="utf-8")
    return path


def str_run(execution_root: Path, **kwargs) -> dict:
    return vdr.run(execution_root, families=("STR",), **kwargs)


def not_made(report: dict) -> list[str]:
    return [f["detail"] for f in report["findings"] if f["code"] == "STR-004"]


def test_str_passes_a_document_naming_every_deliverable_and_building_every_module(tmp_path: Path) -> None:
    """STR-001 to STR-003 hold; several Deliverables named in one cell count by token."""
    execution_root = build_workspace(tmp_path)
    main = write_main(execution_root)

    report = str_run(execution_root)

    assert report["findings"] == []
    assert report["main_document"] == str(main)  # discovered: the one file with these headings
    assert report["families"] == ["STR"]
    assert report["coverage"] == {
        "register_ids": ["DEL-01-01", "DEL-02-01"],
        "allocation": {"DEL-01-01": [27], "DEL-02-01": [28]},
        "examination": {"DEL-01-01": [34], "DEL-02-01": [34]},
    }


def test_combined_report_identifies_register_rows_and_missing_entries(tmp_path: Path) -> None:
    """AC-008: a broken register link and an omitted Allocation entry are separate observations."""
    root = build_workspace(tmp_path)
    write_main(root, MAIN_DOCUMENT.replace("| DEL-01-01 | MOD-01 changes (schema) |\n", ""))
    ledger = root / "_Decomposition" / "ScopeLedger.csv"
    ledger.write_text(ledger.read_text().replace("DEL-01-01", "DEL-02-01"))
    output = tmp_path / "report.json"
    cli = subprocess.run([sys.executable, str(TOOL), str(root), "--families", "XRG,STR",
                          "--json", str(output)], capture_output=True, text=True)

    assert cli.returncode == 1
    report = json.loads(output.read_text())
    assert report["coverage"] == {
        "register_ids": ["DEL-01-01", "DEL-02-01"], "scope_item_ids": ["SOW-001", "SOW-002"],
        "allocation": {"DEL-01-01": [], "DEL-02-01": [27]},
        "examination": {"DEL-01-01": [33], "DEL-02-01": [33]},
    }
    assert ids_for(report, "XRG-003") == ["SOW-001", "DEL-01-01"]
    assert ids_for(report, "STR-001") == ["DEL-01-01"]
    assert "ScopeLedger.csv — SOW-001, SOW-002" in cli.stdout
    assert "Allocation (lines) — DEL-01-01 (missing), DEL-02-01 (27)" in cli.stdout
    assert "Examination and Integrated Path (lines) — DEL-01-01 (33), DEL-02-01 (33)" in cli.stdout


def test_str_001_deliverable_named_nowhere_in_allocation(tmp_path: Path) -> None:
    execution_root = build_workspace(tmp_path)
    write_main(execution_root, MAIN_DOCUMENT.replace(
        "| DEL-02-01 | MOD-02 adds (parser; defines IF-01) |\n",
        "| DEL-02-010 | MOD-02 adds (parser) |\n"))  # a longer identifier is another token

    report = str_run(execution_root)

    assert ids_for(report, "STR-001") == ["DEL-02-01"]
    assert "STR-002" not in codes(report)
    assert report["error_count"] == 1


def test_str_002_deliverable_named_nowhere_in_examination(tmp_path: Path) -> None:
    execution_root = build_workspace(tmp_path)
    write_main(execution_root, MAIN_DOCUMENT.replace("| DEL-01-01 + DEL-02-01 |", "| DEL-02-01 |"))

    report = str_run(execution_root)

    assert codes(report) == {"STR-002": 1}
    assert ids_for(report, "STR-002") == ["DEL-01-01"]


@pytest.mark.parametrize("cell", [
    "DEL-01-01, DEL-02-01", "DEL-01-01 + DEL-02-01", "`DEL-01-01`; `DEL-02-01`", "{DEL-01-01, DEL-02-01}",
])
def test_str_counts_each_identifier_of_a_shared_row(tmp_path: Path, cell: str) -> None:
    execution_root = build_workspace(tmp_path)
    write_main(execution_root, MAIN_DOCUMENT.replace("DEL-01-01 + DEL-02-01", cell))

    assert str_run(execution_root)["findings"] == []


@pytest.mark.parametrize("cell,missing", [
    ("DEL-01-01–DEL-01-03", []),
    ("`DEL-01-01`–`DEL-01-03`", []),
    ("DEL-01-01 through DEL-01-03", []),
    ("DEL-01-01 - DEL-01-03", []),
    ("DEL-01-01, DEL-01-03", ["DEL-01-02"]),          # a list is not a span
    ("DEL-01-03–DEL-01-01", ["DEL-01-02"]),           # nor is a descending pair
    ("DEL-01-01–DEL-02-03", ["DEL-01-02", "DEL-01-03"]),  # nor a pair across Packages
])
def test_str_reads_a_span_of_one_package_as_naming_its_members(tmp_path, cell, missing) -> None:
    """The contract allows a range in prose; only a span within one Package is expanded."""
    extra = {"Name": "n", "Description": "d", "Type": "CODE", "ResponsibleParty": "TBD",
             "AnticipatedArtifacts": "a", "CoversScopeItems": "", "SupportsObjectives": "",
             "ContextEnvelope": "S", "ContextEnvelopeNotes": "", "PhaseHint": "1"}
    execution_root = build_workspace(tmp_path, deliverables=[
        {"DeliverableID": f"DEL-01-0{n}", "PackageID": "PKG-01", **extra} for n in (1, 2, 3)])
    text = MAIN_DOCUMENT.replace("| DEL-01-01 | MOD-01 changes (schema) |", f"| {cell} | MOD-01 changes |")
    write_main(execution_root, text.replace("| DEL-01-01 + DEL-02-01 |", "| DEL-01-01, DEL-01-02, DEL-01-03 |"))

    assert ids_for(str_run(execution_root), "STR-001") == missing


@pytest.mark.parametrize("landing", ["MOD-02 defines (IF-01)", "MOD-02 removes (old parser)", "uses MOD-02"])
def test_str_003_unbuilt_module_without_a_builder(tmp_path: Path, landing: str) -> None:
    """Defining an Interface, removing, or merely naming a Module builds nothing."""
    execution_root = build_workspace(tmp_path)
    write_main(execution_root, MAIN_DOCUMENT.replace("MOD-02 adds (parser; defines IF-01)", landing))

    report = str_run(execution_root)

    assert codes(report) == {"STR-003": 1}
    assert ids_for(report, "STR-003") == ["MOD-02"]


@pytest.mark.parametrize("standing,landing,expected", [
    ("accepted", "MOD-02 changes (parser)", {}),
    ("`proposed`", "`MOD-02` adds", {}),
    ("proposed (pending)", "MOD-02: changes", {}),
    ("accepted", "MOD-02 defines IF-01", {"STR-003": 1}),
    ("exists", "none", {}),
    ("retiring", "none", {}),
])
def test_str_003_reads_standing_and_landing_forms(tmp_path, standing, landing, expected) -> None:
    execution_root = build_workspace(tmp_path)
    text = MAIN_DOCUMENT.replace("| PKG-02 | proposed |", f"| PKG-02 | {standing} |")
    write_main(execution_root, text.replace("MOD-02 adds (parser; defines IF-01)", landing))

    assert codes(str_run(execution_root)) == expected


def test_str_003_a_builder_for_another_module_does_not_count(tmp_path: Path) -> None:
    execution_root = build_workspace(tmp_path)
    write_main(execution_root, MAIN_DOCUMENT.replace(
        "MOD-02 adds (parser; defines IF-01)", "MOD-020 adds; MOD-01 adds; MOD-02 removes"))

    assert ids_for(str_run(execution_root), "STR-003") == ["MOD-02"]


def test_str_absent_sections_are_warnings_naming_the_check_not_made(tmp_path: Path) -> None:
    """An absent section is never passed silently and is no error by itself."""
    execution_root = build_workspace(tmp_path)
    one_module = MAIN_DOCUMENT.split("## 13. Allocation")[0] + "## 14. Examination and Integrated Path\n" \
        + MAIN_DOCUMENT.split("## 14. Examination and Integrated Path\n")[1]
    write_main(execution_root, one_module)

    report = str_run(execution_root)

    assert codes(report) == {"STR-004": 2}
    assert not_made(report) == [
        "STR-001 was not made: the main document has no Allocation section",
        "STR-003 was not made: the main document has no Allocation section",
    ]
    assert report["error_count"] == 0 and report["warning_count"] == 2

    write_main(execution_root, "# Example\n\n## 13. Allocation\n\nDEL-01-01 and DEL-02-01: none.\n")
    assert not_made(str_run(execution_root)) == [
        "STR-002 was not made: the main document has no Examination and Integrated Path section",
        "STR-003 was not made: the main document has no Product Structure section",
    ]


def test_str_unreadable_standing_is_a_warning_and_other_modules_are_still_checked(tmp_path: Path) -> None:
    execution_root = build_workspace(tmp_path)
    text = MAIN_DOCUMENT.replace("| PKG-01 | exists |", "| PKG-01 | TBD |")
    write_main(execution_root, text.replace("MOD-02 adds (parser; defines IF-01)", "none"))

    report = str_run(execution_root)

    assert codes(report) == {"STR-003": 1, "STR-004": 1}
    assert not_made(report) == ["STR-003 was not made: the Standing of MOD-01 cannot be read ('TBD')"]
    assert ids_for(report, "STR-003") == ["MOD-02"]


def test_str_product_structure_without_a_standing_column_is_not_passed_silently(tmp_path: Path) -> None:
    execution_root = build_workspace(tmp_path)
    write_main(execution_root, MAIN_DOCUMENT.replace("| Standing |", "| State |"))

    report = str_run(execution_root)

    assert codes(report) == {"STR-004": 1}
    assert "has no table whose rows open with a MOD-NN identifier" in not_made(report)[0]


def test_str_without_deliverables_register_reports_the_checks_not_made(tmp_path: Path) -> None:
    execution_root = build_workspace(tmp_path)
    write_main(execution_root)
    (execution_root / "_Decomposition" / "Deliverables.csv").unlink()

    report = vdr.run(execution_root, families=("XRG", "STR"))

    assert not_made(report) == [
        "STR-001 was not made: Deliverables.csv is absent from the register folder",
        "STR-002 was not made: Deliverables.csv is absent from the register folder",
    ]
    assert report["skipped"] == ["XRG family (Deliverables.csv and/or ScopeLedger.csv absent)"]
    assert report["coverage"] == {
        "register_ids": None, "scope_item_ids": None, "allocation": None, "examination": None,
    }


@pytest.mark.parametrize("heading", [
    "## 13. Allocation", "#### 13) Allocation", "### 13 Allocation:", "## **13. Allocation**", "## Allocation",
])
def test_str_finds_a_section_at_any_level_whatever_number_leads_it(tmp_path: Path, heading: str) -> None:
    execution_root = build_workspace(tmp_path)
    write_main(execution_root, MAIN_DOCUMENT.replace("## 13. Allocation", heading))

    assert str_run(execution_root)["findings"] == []


def test_str_reads_an_ampersand_in_a_heading_as_and(tmp_path: Path) -> None:
    execution_root = build_workspace(tmp_path)
    write_main(execution_root, MAIN_DOCUMENT.replace(
        "## 14. Examination and Integrated Path", "## 14. Examination & Integrated Path"))

    assert str_run(execution_root)["findings"] == []


def test_str_a_higher_level_section_holds_the_lower_headings_after_it(tmp_path: Path) -> None:
    """A level-one Allocation section runs past the level-two headings that follow it."""
    execution_root = build_workspace(tmp_path)
    text = MAIN_DOCUMENT.replace("## 13. Allocation", "# Allocation")
    write_main(execution_root, text.replace("| DEL-02-01 | MOD-02 adds (parser; defines IF-01) |\n", ""))

    # DEL-02-01 is still named inside the section, in the Examination table below it.
    assert codes(str_run(execution_root)) == {"STR-003": 1}


def test_str_section_runs_to_the_next_heading_of_the_same_or_a_higher_level(tmp_path: Path) -> None:
    """A subsection belongs to its section; text after the section does not."""
    execution_root = build_workspace(tmp_path)
    text = MAIN_DOCUMENT.replace(
        "| DEL-02-01 | MOD-02 adds (parser; defines IF-01) |\n",
        "\n### Second lane\n\n| DEL-02-01 | MOD-02 adds |\n")
    write_main(execution_root, text)
    assert str_run(execution_root)["findings"] == []

    # Named only under Open Issues, DEL-02-01 is outside the Allocation section.
    text = MAIN_DOCUMENT.replace("| DEL-02-01 | MOD-02 adds (parser; defines IF-01) |\n", "")
    write_main(execution_root, text.replace("DEL-09-09 is named", "DEL-02-01, MOD-02 adds, is named"))
    assert codes(str_run(execution_root)) == {"STR-001": 1, "STR-003": 1}


def test_str_ignores_headings_inside_fenced_code(tmp_path: Path) -> None:
    execution_root = build_workspace(tmp_path)
    write_main(execution_root, MAIN_DOCUMENT.replace(
        "| DEL-02-01 | MOD-02 adds (parser; defines IF-01) |\n",
        "\n```\n## 14. Examination and Integrated Path\n```\n\n| DEL-02-01 | MOD-02 adds |\n"))

    assert str_run(execution_root)["findings"] == []


def test_str_main_document_resolution(tmp_path: Path) -> None:
    execution_root = build_workspace(tmp_path)
    decomposition = execution_root / "_Decomposition"
    with pytest.raises(vdr.OperationalError, match="0 Markdown file"):
        str_run(execution_root)

    write_main(execution_root)
    (decomposition / "Notes.md").write_text("# Notes\n\nNo structure section here.\n")
    assert str_run(execution_root)["findings"] == []

    write_main(execution_root, name="Earlier.md")
    with pytest.raises(vdr.OperationalError, match="2 Markdown file"):
        str_run(execution_root)
    explicit = str_run(execution_root, main_document=decomposition / "DECOMPOSITION.md")
    assert explicit["main_document"] == str(decomposition / "DECOMPOSITION.md")
    with pytest.raises(vdr.OperationalError, match="--main-document is not a file"):
        str_run(execution_root, main_document=decomposition / "absent.md")


def test_str_cli_selection_exit_codes_and_read_only(tmp_path: Path) -> None:
    execution_root = build_workspace(tmp_path)
    main = write_main(execution_root, MAIN_DOCUMENT.replace("| DEL-01-01 + DEL-02-01 |", "| DEL-02-01 |"))
    before = {path: path.read_bytes() for path in execution_root.rglob("*") if path.is_file()}

    def cli(*args):
        return subprocess.run([sys.executable, str(TOOL), *map(str, args)], text=True, capture_output=True)

    both = cli(execution_root, "--families", "XRG,STR", "--main-document", main)
    assert both.returncode == 1, both.stdout + both.stderr
    assert "ERROR STR-002 _Decomposition/DECOMPOSITION.md [DEL-01-01]" in both.stdout
    assert f"  Main document: {main}" in both.stdout
    assert cli(execution_root, "--families", "XRG").returncode == 0  # STR is not run unless selected
    assert cli(execution_root).returncode == 0

    main.write_text(MAIN_DOCUMENT.split("## 13. Allocation")[0])
    warned = cli(execution_root, "--families", "STR")
    assert warned.returncode == 0 and "WARNING STR-004" in warned.stdout
    assert cli(execution_root, "--families", "STR", "--strict").returncode == 1

    main.unlink()
    unresolved = cli(execution_root, "--families", "XRG,STR")
    assert unresolved.returncode == 2 and "name it with --main-document" in unresolved.stderr

    listing = cli("--list-checks", "--families", "XRG,STR")
    assert "STR-001" in listing.stdout and "STR-004" in listing.stdout and "XRG-001" in listing.stdout
    assert {path: path.read_bytes() for path in before if path != main} == {
        path: data for path, data in before.items() if path != main}


# --------------------------------------------------------------------------
# The default family's output is an interface: adding STR leaves it unchanged.

XRG_CATALOGUE = """\
code      family  severity description
XRG-001   XRG     ERROR    ScopeLedger DeliverableIDs names a deliverable absent from Deliverables.csv
XRG-002   XRG     ERROR    Deliverables CoversScopeItems names a scope item absent from ScopeLedger.csv
XRG-003   XRG     ERROR    Scope-coverage link is non-reciprocal between ScopeLedger.csv and Deliverables.csv
XRG-004   XRG     WARNING  Ledger item's home Package holds none of its linked deliverables (supporting deliverables in other Packages are allowed)
XRG-005   XRG     ERROR    Scope item's ObjectiveIDs are not propagated to the covering deliverable's SupportsObjectives
XRG-006   XRG     WARNING  IN-scope ledger item has no DeliverableIDs
XRG-007   XRG     ERROR    Non-IN ledger item carries DeliverableIDs
XRG-008   XRG     WARNING  Deliverables.csv row has a blank PhaseHint
XRG-009   XRG     ERROR    ContextBudgetQA.csv and Deliverables.csv cover different deliverable sets
XRG-010   XRG     ERROR    ContextEnvelope disagrees between ContextBudgetQA.csv and Deliverables.csv
XRG-011   XRG     ERROR    IN-scope ledger item has no PackageID
XRG-013   XRG     WARNING  OUT or TBD ledger item has no PackageID (D-GOV-48: every scope item has one Package home)
XRG-014   XRG     ERROR    Ledger item names more than one PackageID (D-GOV-48: exactly one Package home)
XRG-015   XRG     WARNING  Ledger item's PackageID names no Package found in Deliverables.csv
"""

XRG_REPORT = """\
Register validation — execution
  Families: XRG
  Deliverables declared: 2

Findings
  ERROR XRG-005 _Decomposition/ScopeLedger.csv [SOW-001] — SOW-001 maps to OBJ-099, but covering deliverable DEL-01-01 does not support it
  WARNING XRG-008 _Decomposition/Deliverables.csv [DEL-02-01] — DEL-02-01 has a blank PhaseHint

Summary by check code
  ERROR   XRG-005      1  Scope item's ObjectiveIDs are not propagated to the covering deliverable's SupportsObjectives
  WARNING XRG-008      1  Deliverables.csv row has a blank PhaseHint

  ERROR findings:   1
  WARNING findings: 1

  JSON report: report.json
"""

XRG_JSON_KEYS = [
    "tool", "execution_root", "registers_dir", "families", "deliverables_declared",
    "findings_by_code", "error_count", "warning_count", "skipped", "findings",
]


def test_default_xrg_output_is_unchanged_by_the_str_family(tmp_path: Path) -> None:
    """Interface invariant: default and --families XRG output, text and JSON, stay as they were."""
    execution_root = build_workspace(tmp_path)
    decomposition = execution_root / "_Decomposition"
    write_main(execution_root, MAIN_DOCUMENT.split("## 13. Allocation")[0])  # STR would report here
    ledger = list(csv.DictReader((decomposition / "ScopeLedger.csv").open(encoding="utf-8-sig")))
    ledger[0]["ObjectiveIDs"] = "OBJ-099"
    write_csv(decomposition / "ScopeLedger.csv", LEDGER_COLUMNS, ledger)
    deliverables = list(csv.DictReader((decomposition / "Deliverables.csv").open(encoding="utf-8-sig")))
    deliverables[1]["PhaseHint"] = ""
    write_csv(decomposition / "Deliverables.csv", DELIVERABLE_COLUMNS, deliverables)

    def cli(*args):
        return subprocess.run([sys.executable, str(TOOL), *args], text=True, capture_output=True, cwd=tmp_path)

    for selection in ([], ["--families", "XRG"]):
        result = cli("execution", *selection, "--json", "report.json")
        assert (result.returncode, result.stdout, result.stderr) == (1, XRG_REPORT, "")
        report = json.loads((tmp_path / "report.json").read_text())
        assert list(report) == XRG_JSON_KEYS
        assert list(report["findings"][0]) == [
            "code", "family", "severity", "path", "line", "row_id", "row_class", "detail"]
        listing = cli("--list-checks", *selection)
        assert (listing.returncode, listing.stdout) == (0, XRG_CATALOGUE)


# --------------------------------------------------------------------------
# A Deliverable is named by an entry of its own, and a landing is read only
# inside such an entry (regression cases for STR-001 and STR-003).

OWN_ROW = "| DEL-01-01 | MOD-01 changes (schema) |\n"
EXAMINATION_ROW = "| DEL-01-01 + DEL-02-01 | Shared check | yes |\n"


@pytest.mark.parametrize("mention", [
    "\n### DEL-01-01 reference\n\n| DEL-02-02 | none |\n",
    "\n- DEL-01-01 will review the overall change.\n",
    "\nDEL-01-01 is covered by the row above.\n",
    "\n> | DEL-01-01 | MOD-01 changes |\n",
    "\n```\n| DEL-01-01 | MOD-01 changes |\n```\n",
    "| DEL-01-01-legacy | MOD-01 changes |\n",
    "| DEL-01-010 | MOD-01 changes |\n",
    "| MOD-01 | DEL-01-01 changes it |\n",
    "| DEL-02-02 | MOD-01 changes, as DEL-01-01 asked |\n",
    "\n- Reviewed by DEL-01-01: MOD-01 changes\n",
])
def test_str_001_a_mention_that_is_not_the_deliverables_own_entry_does_not_name_it(tmp_path, mention) -> None:
    """STR-001: headings, prose, quotes, fenced code, longer tokens and other rows are not entries."""
    execution_root = build_workspace(tmp_path)
    assert OWN_ROW in MAIN_DOCUMENT
    write_main(execution_root, MAIN_DOCUMENT.replace(
        OWN_ROW + "| DEL-02-01 | MOD-02 adds (parser; defines IF-01) |\n",
        "| DEL-02-01 | MOD-02 adds (parser; defines IF-01) |\n" + mention))

    report = str_run(execution_root)

    assert ids_for(report, "STR-001") == ["DEL-01-01"]
    assert "STR-002" not in codes(report)


@pytest.mark.parametrize("mention", [
    "\n| ObjectiveID | Check |\n|---|---|\n| OBJ-01 | DEL-01-01 carries the integrated path |\n",
    "\n### DEL-01-01 reference\n",
    "\n- DEL-01-01 will review the overall change.\n",
    "\n```\n| DEL-01-01 | Its check | yes |\n```\n",
    "| DEL-01-01-legacy | Its check | yes |\n",
])
def test_str_002_a_mention_that_is_not_the_deliverables_own_entry_does_not_name_it(tmp_path, mention) -> None:
    execution_root = build_workspace(tmp_path)
    assert EXAMINATION_ROW in MAIN_DOCUMENT
    write_main(execution_root, MAIN_DOCUMENT.replace(
        EXAMINATION_ROW, "| DEL-02-01 | Shared check | yes |\n" + mention))

    report = str_run(execution_root)

    assert ids_for(report, "STR-002") == ["DEL-01-01"]
    assert "STR-001" not in codes(report)


@pytest.mark.parametrize("entry", [
    "| DEL-01-01 | MOD-01 changes |\n",
    "| `DEL-01-01` (completed) | MOD-01 changes |\n",
    "| **DEL-01-01** — Schema | MOD-01 changes |\n",
    "\n- DEL-01-01: MOD-01 changes\n",
    "\n- **`DEL-01-01`** — MOD-01 changes\n",
    "\n* DEL-01-01 (completed): none\n",
    "\n1. DEL-01-01 - MOD-01 changes\n",
    "\n- DEL-01-01\n",
    "\n- PKG-01\n  - DEL-01-01: MOD-01 changes\n",
])
def test_str_001_reads_a_table_row_or_a_labelled_list_item_as_an_entry(tmp_path: Path, entry: str) -> None:
    execution_root = build_workspace(tmp_path)
    write_main(execution_root, MAIN_DOCUMENT.replace(
        OWN_ROW + "| DEL-02-01 | MOD-02 adds (parser; defines IF-01) |\n",
        "| DEL-02-01 | MOD-02 adds (parser; defines IF-01) |\n" + entry))

    assert str_run(execution_root)["findings"] == []


LANDING_DOCUMENT = """\
# Example

## Product Structure

| ModuleID | Standing |
|---|---|
| MOD-01 | proposed |
| MOD-02 | accepted |

## Allocation

{allocation}

## Examination and Integrated Path

| DeliverableID | Expected examination |
|---|---|
| DEL-01-01 | A check |
| DEL-02-01 | A check |
"""


def landing_run(tmp_path: Path, allocation: str) -> dict:
    execution_root = build_workspace(tmp_path)
    write_main(execution_root, LANDING_DOCUMENT.format(allocation=allocation))
    return str_run(execution_root)


@pytest.mark.parametrize("allocation,unbuilt", [
    # The Module then its mark.
    ("| DeliverableID | Lands in |\n|---|---|\n| DEL-01-01 | MOD-01 changes; MOD-02 adds |", []),
    # The mark then its Module (the reviewer's row).
    ("| DeliverableID | Lands in |\n|---|---|\n| DEL-01-01 | changes MOD-01 |\n| DEL-02-01 | adds: `MOD-02` |", []),
    # A grid: header cells name Modules, body cells hold marks (the reviewer's grid).
    ("| DeliverableID | MOD-01 |\n|---|---|\n| DEL-01-01 | changes |", ["MOD-02"]),
    ("| DeliverableID | MOD-01 Store | MOD-02 | Notes |\n|---|---|---|---|\n"
     "| DEL-01-01 | changes | | first |\n| DEL-02-01 | defines | adds, changes | second |", []),
    ("| DeliverableID | MOD-01 | MOD-02 |\n|---|---|---|\n| DEL-01-01 | defines | removes |\n| DEL-02-01 | - | - |",
     ["MOD-01", "MOD-02"]),
    # Several Modules sharing one mark, in either direction.
    ("| DEL-01-01 | MOD-01, MOD-02 changes |", []),
    ("| DEL-01-01 | changes MOD-01 and MOD-02 |", []),
    # A Module column and a mark column.
    ("| DeliverableID | Module | Mark |\n|---|---|---|\n| DEL-01-01 | MOD-01 | adds |\n| DEL-02-01 | MOD-02 | removes |",
     ["MOD-02"]),
    # List items, with landings in the item or in items nested under it.
    ("- DEL-01-01: MOD-01 adds\n- DEL-02-01:\n  - MOD-02 changes\n  - MOD-01 removes", []),
    # A segment is read in one direction: this is not "changes MOD-02".
    ("| DEL-01-01 | MOD-01 changes; MOD-02 removes |", ["MOD-02"]),
    ("| DEL-01-01 | adds MOD-01; removes MOD-02 |", ["MOD-02"]),
    # Each landing is read on its own, in its own direction (second review, item 2).
    ("| DEL-01-01 | MOD-01 changes; adds MOD-02 |", []),
    ("| DEL-01-01 | adds MOD-01; MOD-02 changes |", []),
    ("| DEL-01-01 | MOD-01 removes, changes MOD-02 |", ["MOD-01"]),
    ("| DEL-01-01 | MOD-01 changes |\n| DEL-02-01 | adds MOD-02 |", []),
    # Within one landing a mark is not handed on to the Modules after it.
    ("| DEL-01-01 | MOD-01 removes, changes MOD-02, MOD-03 |", ["MOD-01", "MOD-02"]),
    # A comma does not join a Module to a mark.
    ("| DEL-01-01 | MOD-01 adds, MOD-02, changes |", ["MOD-02"]),
    # A note in parentheses is never a source of marks, in any form.
    ("| DEL-01-01 | MOD-02 changes (own crate; defines IF-13; IF-03 kept as is); MOD-01 adds (assembly) |", []),
    ("| DEL-01-01 | MOD-01 defines (MOD-02 changes later); MOD-02 removes (adds nothing) |", ["MOD-01", "MOD-02"]),
    ("| DEL-01-01 | defines MOD-01 (changes MOD-02); MOD-02 (adds) removes |", ["MOD-01", "MOD-02"]),
    ("| DeliverableID | MOD-01 | MOD-02 |\n|---|---|---|\n"
     "| DEL-01-01 | defines (fixture changes downstream) | adds |", ["MOD-01"]),
    ("| DeliverableID | MOD-01 | MOD-02 |\n|---|---|---|\n"
     "| DEL-01-01 | adds (first), changes (later) | `changes` |", []),
    # A grid cell holds a list of marks and nothing else.
    ("| DeliverableID | MOD-01 | MOD-02 |\n|---|---|---|\n| DEL-01-01 | no changes | adds |", ["MOD-01"]),
    ("| DeliverableID | MOD-01 | MOD-02 |\n|---|---|---|\n| DEL-01-01 | removes; changes are deferred | adds |",
     ["MOD-01"]),
    # Words between a Module and a mark do not make a landing.
    ("| DEL-01-01 | MOD-01 adds; MOD-02 is used where MOD-01 changes |", ["MOD-02"]),
    # A longer token is another Module.
    ("| DEL-01-01 | MOD-01 adds; MOD-020 changes; MOD-02-legacy changes |", ["MOD-02"]),
])
def test_str_003_reads_landings_in_three_forms_inside_entries(tmp_path, allocation, unbuilt) -> None:
    report = landing_run(tmp_path, allocation)

    assert ids_for(report, "STR-003") == unbuilt
    assert not_made(report) == []


@pytest.mark.parametrize("outside", [
    "No work marked MOD-02 changes has been allocated.",
    "- MOD-02 changes are deferred.",
    "> | DEL-02-01 | MOD-02 changes |",
    "```\n| DEL-02-01 | MOD-02 changes |\n```",
    "### MOD-02 changes",
    "| Shared thing | Treatment |\n|---|---|\n| A manifest | MOD-02 changes follow the stated order |",
])
def test_str_003_does_not_read_a_landing_outside_a_deliverable_entry(tmp_path: Path, outside: str) -> None:
    report = landing_run(
        tmp_path, "| DeliverableID | Lands in |\n|---|---|\n| DEL-01-01 | MOD-01 changes |\n\n" + outside)

    assert ids_for(report, "STR-003") == ["MOD-02"]


def test_str_003_a_denial_in_prose_is_not_a_landing(tmp_path: Path) -> None:
    """The reviewer's case: the only entry lands nowhere and a sentence denies the landing."""
    report = landing_run(
        tmp_path, "| DEL-01-01 | none |\n\nNo work marked MOD-01 changes has been allocated.")

    assert "STR-003" not in codes(report)  # nothing was read, so nothing is passed or failed
    assert not_made(report) == [
        "STR-003 was not made: no landing could be read in a recognised form from the 1 "
        "Deliverable entry of the Allocation section"]
    assert report["warning_count"] == 1


@pytest.mark.parametrize("allocation,reason", [
    ("| DEL-01-01 | lands in the store |\n| DEL-02-01 | lands in the parser |",
     "no landing could be read in a recognised form from the 2 Deliverable entries of the Allocation section"),
    ("MOD-01 changes and MOD-02 adds, by DEL-01-01.",
     "the Allocation section has no entry for a Deliverable"),
])
def test_str_003_entries_without_a_readable_landing_are_a_check_not_made(tmp_path, allocation, reason) -> None:
    report = landing_run(tmp_path, allocation)

    assert "STR-003" not in codes(report)
    assert f"STR-003 was not made: {reason}" in not_made(report)


def test_str_003_ignores_a_fenced_or_quoted_product_structure_table(tmp_path: Path) -> None:
    execution_root = build_workspace(tmp_path)
    text = LANDING_DOCUMENT.format(allocation="| DEL-01-01 | MOD-01 adds; MOD-02 adds |")
    write_main(execution_root, text.replace(
        "## Allocation", "```\n| ModuleID | Standing |\n|---|---|\n| MOD-09 | proposed |\n```\n\n## Allocation"))

    assert ids_for(str_run(execution_root), "STR-003") == []


@pytest.mark.parametrize("following", [
    "> MOD-02 changes",
    "### MOD-02 changes",
    "```\nMOD-02 changes\n```",
    "\nMOD-02 changes, in a later paragraph.",
])
def test_str_003_a_list_entry_does_not_take_in_a_quote_heading_fence_or_later_paragraph(tmp_path, following) -> None:
    """Only the item's own wrapped lines and the items nested under it belong to an entry."""
    report = landing_run(tmp_path, "- DEL-01-01: MOD-01 adds\n- DEL-02-01: none\n" + following)

    assert ids_for(report, "STR-003") == ["MOD-02"]

    wrapped = landing_run(tmp_path / "wrapped", "- DEL-01-01: MOD-01 adds\n- DEL-02-01: lands in\n  MOD-02 changes")
    assert ids_for(wrapped, "STR-003") == []


# --------------------------------------------------------------------------
# Fenced code, read as CommonMark reads it (second review, item 1).

NESTED_FENCE = "````markdown\n```\n{row}\n```\n````"


@pytest.mark.parametrize("fenced", [
    NESTED_FENCE.format(row="| DEL-01-01 | MOD-01 changes |"),          # the reviewer's case
    "~~~~\n~~~\n| DEL-01-01 | MOD-01 changes |\n~~~\n~~~~",
    "```\n~~~\n| DEL-01-01 | MOD-01 changes |\n~~~\n```",              # the other character is content
    "~~~\n```\n| DEL-01-01 | MOD-01 changes |\n```\n~~~",
    "`````\n````\n```\n| DEL-01-01 | MOD-01 changes |\n```\n````\n`````",
    "```\n``` not a closing fence\n| DEL-01-01 | MOD-01 changes |\n```",
    "  ```text\n  | DEL-01-01 | MOD-01 changes |\n  ```",
    "```\n| DEL-01-01 | MOD-01 changes |",                               # unclosed: runs to the end
])
def test_str_001_a_row_inside_nested_fenced_code_is_not_an_entry(tmp_path: Path, fenced: str) -> None:
    """With DEL-01-02's the only real Allocation row, DEL-01-01 has no entry."""
    extra = {"Name": "n", "Description": "d", "Type": "CODE", "ResponsibleParty": "TBD",
             "AnticipatedArtifacts": "a", "CoversScopeItems": "", "SupportsObjectives": "",
             "ContextEnvelope": "S", "ContextEnvelopeNotes": "", "PhaseHint": "1"}
    execution_root = build_workspace(tmp_path, deliverables=[
        {"DeliverableID": f"DEL-01-0{n}", "PackageID": "PKG-01", **extra} for n in (1, 2)])
    main = write_main(execution_root, (
        "# Example\n\n## Product Structure\n\n| ModuleID | Standing |\n|---|---|\n| MOD-01 | proposed |\n\n"
        "## Examination and Integrated Path\n\n| DeliverableID | Check |\n|---|---|\n"
        "| DEL-01-01 | A check |\n| DEL-01-02 | A check |\n\n"
        "## Allocation\n\n| DeliverableID | Lands in |\n|---|---|\n| DEL-01-02 | MOD-01 changes |\n\n"
        + fenced + "\n"))

    report = str_run(execution_root)

    assert codes(report) == {"STR-001": 1}
    assert ids_for(report, "STR-001") == ["DEL-01-01"]
    cli = subprocess.run([sys.executable, str(TOOL), str(execution_root), "--families", "STR",
                          "--main-document", str(main)], text=True, capture_output=True)
    assert cli.returncode == 1


def test_str_a_fence_closes_on_the_same_character_at_least_as_long(tmp_path: Path) -> None:
    """After a three-backtick block closed by four backticks, a real row is read again."""
    execution_root = build_workspace(tmp_path)
    write_main(execution_root, MAIN_DOCUMENT.replace(
        OWN_ROW, "\n```\n| DEL-09-09 | an example |\n````\n\n" + OWN_ROW))

    assert str_run(execution_root)["findings"] == []


def test_str_a_heading_or_table_inside_nested_fenced_code_is_not_read(tmp_path: Path) -> None:
    execution_root = build_workspace(tmp_path)
    example = NESTED_FENCE.format(
        row="## 13. Allocation\n\n| DEL-01-01 | MOD-01 changes |\n\n## 11. Product Structure\n\n"
            "| ModuleID | Standing |\n|---|---|\n| MOD-09 | proposed |")
    write_main(execution_root, MAIN_DOCUMENT.replace("## 12. Interface Register", example + "\n\n## 12. Interface Register"))

    assert str_run(execution_root)["findings"] == []  # no second Allocation section, no MOD-09

    write_main(execution_root, MAIN_DOCUMENT.replace(
        EXAMINATION_ROW, "| DEL-02-01 | Shared check | yes |\n\n" + NESTED_FENCE.format(row="| DEL-01-01 | Its check | yes |") + "\n"))
    assert ids_for(str_run(execution_root), "STR-002") == ["DEL-01-01"]


# --------------------------------------------------------------------------
# The report file (second review, item 5).

def test_str_report_that_cannot_be_written_is_exit_2_and_xrg_alone_is_as_before(tmp_path: Path) -> None:
    execution_root = build_workspace(tmp_path)
    main = write_main(execution_root)
    target = tmp_path / "a-directory"
    target.mkdir()

    def cli(*args):
        return subprocess.run([sys.executable, str(TOOL), str(execution_root), *map(str, args)],
                              text=True, capture_output=True)

    (target / "report.json").write_text("{}")
    for unwritable in (target, target / "report.json" / "under-a-file"):
        failed = cli("--families", "XRG,STR", "--main-document", main, "--json", unwritable)
        assert failed.returncode == 2, failed.stderr
        assert failed.stderr.startswith(f"ERROR: report not written: {unwritable}: ")
        assert failed.stderr.count("\n") == 1 and "Traceback" not in failed.stderr

    # Interface invariant: with XRG alone the tool handles this no differently than before.
    default = cli("--json", target)
    assert default.returncode == 1 and "IsADirectoryError" in default.stderr

    # Missing parent directories of the report are created, as they always were.
    nested = tmp_path / "new" / "folders" / "report.json"
    assert cli("--families", "XRG,STR", "--main-document", main, "--json", nested).returncode == 0
    assert json.loads(nested.read_text())["families"] == ["XRG", "STR"]
