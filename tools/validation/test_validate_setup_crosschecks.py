"""Synthetic read-only XSU setup cross-checks; no live project corpus."""
from __future__ import annotations

import csv
import json
import subprocess
import sys
from pathlib import Path

import pytest

VALIDATION_DIR = Path(__file__).resolve().parent
import validate_setup_crosschecks as xsu
from validate_decomposition_registers import OperationalError

TOOL = VALIDATION_DIR / "validate_setup_crosschecks.py"

COLUMNS = ["DeliverableID", "PackageID", "Name", "CoversScopeItems", "SupportsObjectives", "PhaseHint"]
# id: (PackageID, CoversScopeItems, SupportsObjectives, PhaseHint)
REGISTER = {
    "DEL-01-01": ("PKG-01", "SOW-001;SOW-002", "OBJ-001", "1"),
    "DEL-01-02": ("PKG-01", "SOW-003", "OBJ-001;OBJ-002", "2 - after DEL-01-01"),
    "DEL-02-01": ("PKG-02", "SOW-004", "OBJ-002", "3 - after the first two"),
}
NEEDS = {"DEL-01-01": [], "DEL-01-02": ["DEL-01-01"], "DEL-02-01": ["DEL-01-02"]}
MAIN_DOCUMENT = """\
# Example — Decomposition

## 13. Allocation

| DeliverableID | Lands in |
|---|---|
| DEL-01-01 | MOD-01 adds |
| DEL-01-02 | MOD-01 changes |
| DEL-02-01 | MOD-01 changes |

- **MOD-01 order:** DEL-01-01 > DEL-01-02 > DEL-02-01

## 14. Examination and Integrated Path

Outside Allocation an order is not read: DEL-02-01 > DEL-01-01.
"""


def write_register(execution_root: Path, register: dict[str, tuple[str, str, str, str]]) -> None:
    path = execution_root / "_Decomposition" / "Deliverables.csv"
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(COLUMNS)
        for deliverable_id, (package, covers, supports, phase) in register.items():
            writer.writerow([deliverable_id, package, "n", covers, supports, phase])


def write_scope(execution_root: Path, deliverable_id: str, package: str, scope_refs: str,
                objective_refs: str, folder: str | None = None) -> Path:
    folder_path = execution_root / package / (folder or deliverable_id)
    folder_path.mkdir(parents=True, exist_ok=True)
    path = folder_path / "ScopeOfWork.md"
    path.write_text(
        "---\nschema: chirality-deliverable-sow/v1\n"
        f"deliverable_id: {deliverable_id}\npackage_id: {package}\n"
        "decomposition_basis: execution/_Decomposition/DECOMPOSITION.md\n"
        f"project_scope_refs: [{scope_refs}]\npackage_objective_refs: [{objective_refs}]\n"
        "---\n\n# Scope\n", encoding="utf-8")
    return path


def write_needs(execution_root: Path, deliverable_id: str, sources: list[str]) -> Path:
    package = "PKG-" + deliverable_id.split("-")[1]
    folder = execution_root / package / deliverable_id
    folder.mkdir(parents=True, exist_ok=True)
    body = "".join(f"  - from: {source}\n    condition: The earlier result is in place.\n" for source in sources)
    path = folder / "deliverable.yaml"
    path.write_text(f"id: {deliverable_id}\nneeds:" + (f"\n{body}" if body else " []\n"), encoding="utf-8")
    return path


def build(tmp_path: Path, register=None, needs=None, main: str | None = MAIN_DOCUMENT) -> Path:
    """A consistent three-deliverable execution root; arguments replace a part."""
    execution_root = tmp_path / "execution"
    register = REGISTER if register is None else register
    write_register(execution_root, register)
    for deliverable_id, (package, covers, supports, _) in REGISTER.items():
        write_scope(execution_root, deliverable_id, package,
                    covers.replace(";", ", "), supports.replace(";", ", "))
    for deliverable_id, sources in (NEEDS if needs is None else needs).items():
        write_needs(execution_root, deliverable_id, sources)
    if main is not None:
        (execution_root / "_Decomposition" / "DECOMPOSITION.md").write_text(main, encoding="utf-8")
    return execution_root


def found(report: dict, code: str | None = None) -> list[tuple[str, str, str | None]]:
    return [(f["code"], f["severity"], f["row_id"]) for f in report["findings"]
            if code is None or f["code"] == code]


def test_consistent_setup_passes_and_counts_what_it_read(tmp_path: Path) -> None:
    report = xsu.run(build(tmp_path))

    assert report["findings"] == [] and report["skipped"] == []
    assert report["families"] == ["XSU"] and report["deliverables_declared"] == 3
    assert report["summary"] == {
        "deliverable_yaml_read": 3, "scopes_read": 3,
        "deliverable_needs_compared": 2, "deliverable_needs_not_compared": 0,
        "order_chains_read": 1, "order_pairs_checked": 2,
        "order_pairs_without_deliverable_yaml": 0,
    }


def test_xsu_001_scope_identity_absent_from_the_register(tmp_path: Path) -> None:
    execution_root = build(tmp_path)
    write_scope(execution_root, "DEL-02-02", "PKG-02", "SOW-004", "OBJ-002")

    report = xsu.run(execution_root)

    assert found(report) == [("XSU-001", "ERROR", "DEL-02-02")]
    assert report["findings"][0]["path"] == "PKG-02/DEL-02-02/ScopeOfWork.md"
    assert report["summary"]["scopes_read"] == 4


def test_xsu_002_package_differs_from_the_register(tmp_path: Path) -> None:
    execution_root = build(tmp_path)
    (execution_root / "PKG-02" / "DEL-02-01" / "ScopeOfWork.md").unlink()
    write_scope(execution_root, "DEL-02-01", "PKG-01", "SOW-004", "OBJ-002", folder="DEL-02-01_moved")

    assert found(xsu.run(execution_root)) == [("XSU-002", "ERROR", "DEL-02-01")]


@pytest.mark.parametrize("scope_refs,objective_refs,expected", [
    ("SOW-001, SOW-002", "OBJ-001", []),
    ("SOW-002, SOW-001", "OBJ-001", []),  # order is not compared
    ("SOW-001, SOW-002, SOW-009", "OBJ-001", [("XSU-003", "ERROR", "DEL-01-01")]),
    ("SOW-001", "OBJ-001", [("XSU-003", "WARNING", "DEL-01-01")]),
    ("SOW-001, SOW-002", "OBJ-001, OBJ-009", [("XSU-003", "ERROR", "DEL-01-01")]),
    ("SOW-001, SOW-009", "OBJ-002",
     [("XSU-003", "ERROR", "DEL-01-01"), ("XSU-003", "WARNING", "DEL-01-01"),
      ("XSU-003", "ERROR", "DEL-01-01"), ("XSU-003", "WARNING", "DEL-01-01")]),
])
def test_xsu_003_references_against_the_register_row(tmp_path, scope_refs, objective_refs, expected) -> None:
    """A reference the register does not hold is an ERROR; one the frontmatter omits a WARNING."""
    execution_root = build(tmp_path)
    write_scope(execution_root, "DEL-01-01", "PKG-01", scope_refs, objective_refs)

    report = xsu.run(execution_root)

    assert found(report) == expected
    assert report["error_count"] == sum(severity == "ERROR" for _, severity, _ in expected)
    assert report["warning_count"] == sum(severity == "WARNING" for _, severity, _ in expected)


def test_xsu_004_need_of_a_strictly_later_phase(tmp_path: Path) -> None:
    needs = {"DEL-01-01": ["DEL-02-01"], "DEL-01-02": ["DEL-01-01"], "DEL-02-01": []}
    execution_root = build(tmp_path, needs=needs, main=None)

    report = xsu.run(execution_root)

    assert found(report) == [("XSU-004", "ERROR", "DEL-01-01")]
    assert report["findings"][0]["path"] == "PKG-01/DEL-01-01/deliverable.yaml#needs[0]"
    assert "DEL-01-01 (phase 1) declares a need of DEL-02-01 (phase 3)" in report["findings"][0]["detail"]


def test_xsu_004_same_phase_and_non_deliverable_sources_are_no_finding(tmp_path: Path) -> None:
    register = dict(REGISTER, **{"DEL-01-02": ("PKG-01", "SOW-003", "OBJ-001;OBJ-002", "1")})
    needs = {"DEL-01-01": ["DEL-01-02", "unknown", "external:supplier", "doc:README.md"],
             "DEL-01-02": [], "DEL-02-01": ["DEL-01-01"]}

    report = xsu.run(build(tmp_path, register=register, needs=needs, main=None))

    assert report["findings"] == []
    assert report["summary"]["deliverable_needs_compared"] == 2


def test_xsu_004_a_cycle_of_the_needs_graph_is_not_reported_again(tmp_path: Path) -> None:
    """Two Deliverables in one cycle are exempt; the deliverables check query reports the cycle."""
    needs = {"DEL-01-01": ["DEL-02-01"], "DEL-01-02": [], "DEL-02-01": ["DEL-01-02", "DEL-01-01"]}
    assert xsu.run(build(tmp_path, needs=needs, main=None))["findings"] == []

    # Outside the cycle {DEL-01-01, DEL-02-01}, a later-phase source is still reported.
    needs = {"DEL-01-01": ["DEL-02-01", "DEL-01-02"], "DEL-01-02": [], "DEL-02-01": ["DEL-01-01"]}
    report = xsu.run(build(tmp_path / "second", needs=needs, main=None))
    assert [f["detail"].split(",")[0] for f in report["findings"]] == [
        "DEL-01-01 (phase 1) declares a need of DEL-01-02 (phase 2)"]


@pytest.mark.parametrize("hint", ["", "TBD", "P3", "after DEL-01-01", "Phase 3"])
def test_xsu_004_phase_hint_without_a_leading_integer_is_counted_not_reported(tmp_path: Path, hint: str) -> None:
    register = dict(REGISTER, **{"DEL-02-01": ("PKG-02", "SOW-004", "OBJ-002", hint)})
    needs = {"DEL-01-01": ["DEL-02-01"], "DEL-01-02": ["DEL-01-01"], "DEL-02-01": ["DEL-01-02"]}

    report = xsu.run(build(tmp_path, register=register, needs=needs, main=None))

    assert report["findings"] == []
    assert report["summary"]["deliverable_needs_compared"] == 1
    assert report["summary"]["deliverable_needs_not_compared"] == 2


def test_xsu_004_a_source_without_a_register_row_is_counted_not_reported(tmp_path: Path) -> None:
    needs = {"DEL-01-01": ["DEL-09-09"], "DEL-01-02": [], "DEL-02-01": []}

    report = xsu.run(build(tmp_path, needs=needs, main=None))

    assert report["findings"] == []
    assert report["summary"]["deliverable_needs_not_compared"] == 1


def test_xsu_005_order_carried_by_no_need(tmp_path: Path) -> None:
    needs = {"DEL-01-01": [], "DEL-01-02": ["DEL-01-01"], "DEL-02-01": []}

    report = xsu.run(build(tmp_path, needs=needs))

    assert found(report) == [("XSU-005", "ERROR", "DEL-02-01")]
    finding = report["findings"][0]
    assert finding["path"] == "_Decomposition/DECOMPOSITION.md" and finding["line"] == 11
    assert finding["detail"] == "order DEL-01-02 > DEL-02-01: DEL-02-01 declares no need of DEL-01-02"
    assert report["summary"]["order_pairs_checked"] == 2


def test_xsu_006_order_reached_only_through_other_needs(tmp_path: Path) -> None:
    main = MAIN_DOCUMENT.replace("DEL-01-01 > DEL-01-02 > DEL-02-01", "DEL-01-01 > DEL-02-01")

    report = xsu.run(build(tmp_path, main=main))

    assert found(report) == [("XSU-006", "WARNING", "DEL-02-01")]
    assert report["error_count"] == 0 and report["warning_count"] == 1
    assert "reaches it only through other needs" in report["findings"][0]["detail"]


@pytest.mark.parametrize("order,chains,pairs", [
    ("DEL-01-01 -> DEL-01-02 -> DEL-02-01", 1, 2),
    ("`DEL-01-01` > `DEL-01-02` > `DEL-02-01`", 1, 2),
    ("DEL-01-01>DEL-01-02", 1, 1),
    ("DEL-01-01 >\n  DEL-01-02", 1, 1),
    ("DEL-01-01 > DEL-01-02; DEL-01-02 > DEL-02-01", 2, 2),
    ("DEL-01-01 > DEL-01-02, and again DEL-01-01 > DEL-01-02", 2, 1),
])
def test_order_notation_forms_that_are_read(tmp_path: Path, order: str, chains: int, pairs: int) -> None:
    main = MAIN_DOCUMENT.replace("DEL-01-01 > DEL-01-02 > DEL-02-01", order)

    report = xsu.run(build(tmp_path, main=main))

    assert report["findings"] == []
    assert report["summary"]["order_chains_read"] == chains
    assert report["summary"]["order_pairs_checked"] == pairs


@pytest.mark.parametrize("order", [
    "DEL-02-01, then DEL-01-02, then DEL-01-01",
    "DEL-02-01 before DEL-01-01",
    "DEL-02-01 → DEL-01-01",
    "DEL-02-01 (first) > the rest",
])
def test_an_order_stated_otherwise_is_not_read_and_zero_chains_is_visible(tmp_path: Path, order: str) -> None:
    main = MAIN_DOCUMENT.replace("DEL-01-01 > DEL-01-02 > DEL-02-01", order)
    execution_root = build(tmp_path, main=main)

    report = xsu.run(execution_root)

    assert report["findings"] == []
    assert report["summary"]["order_chains_read"] == 0
    cli = subprocess.run([sys.executable, str(TOOL), str(execution_root)], text=True, capture_output=True)
    assert "  Order chains read in Allocation (written with > or ->): 0\n" in cli.stdout


def test_order_pair_whose_later_deliverable_has_no_deliverable_yaml_is_counted(tmp_path: Path) -> None:
    execution_root = build(tmp_path, needs={"DEL-01-01": [], "DEL-01-02": ["DEL-01-01"]})

    report = xsu.run(execution_root)

    assert report["findings"] == []
    assert report["summary"]["order_pairs_checked"] == 1
    assert report["summary"]["order_pairs_without_deliverable_yaml"] == 1


def test_checks_that_cannot_be_made_are_named_as_skipped(tmp_path: Path) -> None:
    execution_root = build(tmp_path, main=MAIN_DOCUMENT.split("## 13. Allocation")[0]
                           + "## 14. Examination and Integrated Path\n\nDEL-01-01.\n")
    assert xsu.run(execution_root)["skipped"] == [
        "XSU-005 and XSU-006 (the main document has no Allocation section)"]

    (execution_root / "_Decomposition" / "DECOMPOSITION.md").unlink()
    unresolved = xsu.run(execution_root)
    assert unresolved["main_document"] is None
    assert len(unresolved["skipped"]) == 1
    assert unresolved["skipped"][0].startswith(
        "XSU-005 and XSU-006 (main decomposition document not resolved: 0 Markdown file(s)")

    (execution_root / "_Decomposition" / "Deliverables.csv").unlink()
    write_scope(execution_root, "DEL-01-01", "PKG-09", "SOW-999", "OBJ-999")
    without_register = xsu.run(execution_root)
    assert without_register["findings"] == []
    assert without_register["skipped"][0] == "XSU-001 to XSU-004 (Deliverables.csv absent)"
    assert without_register["summary"] == {"deliverable_yaml_read": 3, "scopes_read": 4}


def test_registers_dir_and_main_document_options(tmp_path: Path) -> None:
    execution_root = build(tmp_path)
    registers = tmp_path / "docs" / "registers"
    registers.mkdir(parents=True)
    (execution_root / "_Decomposition" / "Deliverables.csv").rename(registers / "Deliverables.csv")
    main = tmp_path / "docs" / "Decomposition.md"
    (execution_root / "_Decomposition" / "DECOMPOSITION.md").rename(main)

    report = xsu.run(execution_root, registers_dir=registers, main_document=main)

    assert report["findings"] == [] and report["skipped"] == []
    assert report["summary"]["order_chains_read"] == 1
    with pytest.raises(OperationalError, match="--main-document is not a file"):
        xsu.run(execution_root, registers_dir=registers, main_document=tmp_path / "absent.md")
    with pytest.raises(OperationalError, match="--registers-dir is not a directory"):
        xsu.run(execution_root, registers_dir=tmp_path / "absent")


def test_unusable_inputs_are_operational_not_findings(tmp_path: Path) -> None:
    execution_root = build(tmp_path)
    yaml_path = execution_root / "PKG-01" / "DEL-01-02" / "deliverable.yaml"
    good = yaml_path.read_text()
    yaml_path.write_text("id: DEL-01-02\nneeds: [\n")
    with pytest.raises(OperationalError, match="deliverable.yaml unusable: PKG-01/DEL-01-02/deliverable.yaml"):
        xsu.run(execution_root)
    yaml_path.write_text(good.replace("id: DEL-01-02", "id: DEL-01-09"))
    with pytest.raises(OperationalError, match="disagrees with deliverable identity DEL-01-02"):
        xsu.run(execution_root)
    yaml_path.write_text(good)

    (execution_root / "PKG-01" / "DEL-01-02" / "ScopeOfWork.md").write_text("# no frontmatter\n")
    with pytest.raises(OperationalError, match="ScopeOfWork.md frontmatter unusable: PKG-01/DEL-01-02/ScopeOfWork.md"):
        xsu.run(execution_root)
    with pytest.raises(OperationalError, match="EXECUTION_ROOT is not a directory"):
        xsu.run(tmp_path / "absent")


def test_only_localities_under_package_folders_are_read(tmp_path: Path) -> None:
    """A deliverable.yaml or scope kept elsewhere, such as a snapshot, is not setup's file."""
    execution_root = build(tmp_path)
    snapshot = execution_root / "_Decomposition" / "checkpoint_snapshots" / "G1" / "PKG-01" / "DEL-01-01"
    snapshot.mkdir(parents=True)
    (snapshot / "deliverable.yaml").write_text("id: DEL-01-01\nneeds: [\n")
    (snapshot / "ScopeOfWork.md").write_text("# no frontmatter\n")

    report = xsu.run(execution_root)

    assert report["findings"] == []
    assert report["summary"]["deliverable_yaml_read"] == 3 and report["summary"]["scopes_read"] == 3


def test_cli_exit_codes_json_strict_catalogue_and_read_only(tmp_path: Path) -> None:
    execution_root = build(tmp_path)
    before = {path: path.read_bytes() for path in execution_root.rglob("*") if path.is_file()}

    def cli(*args):
        return subprocess.run([sys.executable, str(TOOL), *map(str, args)], text=True, capture_output=True)

    report_path = tmp_path / "out" / "report.json"
    clean = cli(execution_root, "--json", report_path)
    assert clean.returncode == 0, clean.stdout + clean.stderr
    assert clean.stdout.startswith(f"Setup cross-check — {execution_root}\n  Families: XSU\n")
    assert json.loads(report_path.read_text())["findings"] == []
    assert {path: path.read_bytes() for path in before} == before

    write_scope(execution_root, "DEL-01-01", "PKG-01", "SOW-001", "OBJ-001")  # omits SOW-002
    warned = cli(execution_root)
    assert warned.returncode == 0 and "WARNING XSU-003 PKG-01/DEL-01-01/ScopeOfWork.md [DEL-01-01]" in warned.stdout
    assert cli(execution_root, "--strict").returncode == 1

    write_scope(execution_root, "DEL-01-01", "PKG-01", "SOW-001, SOW-002, SOW-009", "OBJ-001")
    failed = cli(execution_root)
    assert failed.returncode == 1 and "ERROR XSU-003" in failed.stdout
    assert "  ERROR findings:   1\n  WARNING findings: 0\n" in failed.stdout

    (execution_root / "PKG-01" / "DEL-01-01" / "deliverable.yaml").write_text("needs: []\n")
    unusable = cli(execution_root)
    assert unusable.returncode == 2 and unusable.stderr.startswith("ERROR: deliverable.yaml unusable")
    assert cli(tmp_path / "absent").returncode == 2
    assert cli().returncode == 2

    listing = cli("--list-checks")
    assert listing.returncode == 0
    lines = listing.stdout.splitlines()
    assert lines[0].split() == ["code", "family", "severity", "description"]
    assert [line.split()[0] for line in lines[1:]] == [f"XSU-00{n}" for n in range(1, 7)]
    assert all(description for _, _, description in xsu.CHECKS.values())


def test_run_is_deterministic(tmp_path: Path) -> None:
    needs = {"DEL-01-01": ["DEL-02-01"], "DEL-01-02": [], "DEL-02-01": []}
    execution_root = build(tmp_path, needs=needs)
    write_scope(execution_root, "DEL-01-01", "PKG-02", "SOW-009", "OBJ-001")

    report = xsu.run(execution_root)

    assert report == xsu.run(execution_root)
    assert report["findings_by_code"] == {"XSU-002": 1, "XSU-003": 3, "XSU-004": 1, "XSU-005": 2}
