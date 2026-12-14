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
        "deliverable_yaml_read": 3, "scopes_found": 3, "scopes_read": 3,
        "deliverable_needs_compared": 2, "deliverable_needs_not_compared": 0,
        "order_chains_read": 1, "order_declarations_not_read": 0,
        "order_pairs_checked": 2, "order_pairs_without_deliverable_yaml": 0,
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
    ("DEL-01-01\n  -> DEL-01-02 (examined against IF-01). Coverage stays > 80%", 1, 1),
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
])
def test_an_order_stated_otherwise_is_not_read_and_zero_chains_is_visible(tmp_path: Path, order: str) -> None:
    main = MAIN_DOCUMENT.replace("DEL-01-01 > DEL-01-02 > DEL-02-01", order)
    execution_root = build(tmp_path, main=main)

    report = xsu.run(execution_root)

    assert report["findings"] == []
    assert report["summary"]["order_chains_read"] == 0
    cli = subprocess.run([sys.executable, str(TOOL), str(execution_root)], text=True, capture_output=True)
    assert '  Order chains read in Allocation (declared with "order:", joined by > or ->): 0\n' in cli.stdout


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
        "XSU-005 to XSU-007 (the main document has no Allocation section)"]

    (execution_root / "_Decomposition" / "DECOMPOSITION.md").unlink()
    unresolved = xsu.run(execution_root)
    assert unresolved["main_document"] is None
    assert len(unresolved["skipped"]) == 1
    assert unresolved["skipped"][0].startswith(
        "XSU-005 to XSU-007 (main decomposition document not resolved: 0 Markdown file(s)")

    (execution_root / "_Decomposition" / "Deliverables.csv").unlink()
    write_scope(execution_root, "DEL-01-01", "PKG-09", "SOW-999", "OBJ-999")
    without_register = xsu.run(execution_root)
    assert without_register["findings"] == []
    assert without_register["skipped"][0] == (
        "XSU-001 to XSU-004 (Deliverables.csv absent; no ScopeOfWork.md was read)")
    assert without_register["summary"] == {"deliverable_yaml_read": 3, "scopes_found": 4, "scopes_read": 0}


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
    assert [line.split()[0] for line in lines[1:]] == [f"XSU-00{n}" for n in range(1, 8)]
    assert all(description for _, _, description in xsu.CHECKS.values())


def test_run_is_deterministic(tmp_path: Path) -> None:
    needs = {"DEL-01-01": ["DEL-02-01"], "DEL-01-02": [], "DEL-02-01": []}
    execution_root = build(tmp_path, needs=needs)
    write_scope(execution_root, "DEL-01-01", "PKG-02", "SOW-009", "OBJ-001")

    report = xsu.run(execution_root)

    assert report == xsu.run(execution_root)
    assert report["findings_by_code"] == {"XSU-002": 1, "XSU-003": 3, "XSU-004": 1, "XSU-005": 2}


# --------------------------------------------------------------------------
# An order is read only where it is declared (independent review of pull
# request 72, findings 3, 4 and 6).

NO_NEEDS = {"DEL-01-01": [], "DEL-01-02": [], "DEL-02-01": []}


def allocation_of(body: str) -> str:
    return f"# Example\n\n## 13. Allocation\n\n{body}\n\n## 14. Examination and Integrated Path\n\nNone.\n"


@pytest.mark.parametrize("body", [
    "The text DEL-01-01 > DEL-01-02 compares alphabetical rank, not work order.",
    "> An example we rejected: DEL-01-01 > DEL-01-02",
    "| Note | Text |\n|---|---|\n| Rejected | The discarded sequence was DEL-01-01 > DEL-01-02. |",
    "```\n- MOD-01 order: DEL-01-01 > DEL-01-02\n```",
    "> Reviewed with DEL-01-01\n> DEL-01-02 was not affected.",
    "> - MOD-01 order: DEL-01-01 > DEL-01-02",
    "### MOD-01 order: DEL-01-01 > DEL-01-02",
    "- MOD-01 order: DEL-01-01\n> DEL-01-02",                   # a quote marker is not a joiner
    "- MOD-01 order: DEL-01-01\n  > DEL-01-02 was quoted",
    "- MOD-01 order:\n### DEL-01-01 > DEL-01-02",
    "````markdown\n```\n- MOD-01 order: DEL-01-01 > DEL-01-02\n```\n````",   # second review, item 3
    "~~~~\n~~~\n- MOD-01 order: DEL-01-01 > DEL-01-02\n~~~\n~~~~",
    "MOD-01 order: DEL-01-01 > DEL-01-02",                      # prose, not a list item or a cell
    "- DEL-01-01 > DEL-01-02",                                  # not declared with the word and a colon
    "- MOD-01 order. DEL-01-01 > DEL-01-02",                    # no colon
    "- MOD-01 order: DEL-01-01, then DEL-01-02",                # declared, but stated in prose
])
def test_xsu_005_reads_no_order_from_an_example_a_comparison_or_undeclared_prose(tmp_path, body) -> None:
    """With no need declared anywhere, a chain read from any of these would be an XSU-005."""
    report = xsu.run(build(tmp_path, needs=NO_NEEDS, main=allocation_of(body)))

    assert report["findings"] == []
    assert report["summary"]["order_chains_read"] == 0
    assert report["summary"]["order_declarations_not_read"] == 0


@pytest.mark.parametrize("body,chain", [
    ("- MOD-01 order: DEL-01-01 > DEL-01-02", ["DEL-01-01", "DEL-01-02"]),
    ("- **`MOD-01` order:** `DEL-01-01` -> `DEL-01-02` > `DEL-02-01`. Examined against IF-01.",
     ["DEL-01-01", "DEL-01-02", "DEL-02-01"]),
    ("| Module | Treatment |\n|---|---|\n| MOD-01 | Order: DEL-01-01 > DEL-01-02 |", ["DEL-01-01", "DEL-01-02"]),
    ("- MOD-01 order: DEL-01-01 >\n  DEL-01-02 (the second is examined against IF-01)", ["DEL-01-01", "DEL-01-02"]),
    ("1. MOD-01\n   order: DEL-01-01 > DEL-01-02", ["DEL-01-01", "DEL-01-02"]),
])
def test_a_declared_order_is_read_in_a_list_item_or_a_table_cell(tmp_path, body, chain) -> None:
    report = xsu.run(build(tmp_path, needs=NO_NEEDS, main=allocation_of(body)))

    assert report["summary"]["order_chains_read"] == 1
    assert [f["detail"].split(":")[0] for f in report["findings"]] == [
        f"order {earlier} > {later}" for earlier, later in zip(chain, chain[1:])]
    assert set(f["code"] for f in report["findings"]) == {"XSU-005"}


@pytest.mark.parametrize("body", [
    "- MOD-01 order: DEL-01-01 > DEL-01-02-legacy",             # the reviewer's case
    "- MOD-01 order: DEL-01-XX > DEL-01-YY",                    # second review: no element is one
    "- MOD-01 order: first > second",
    "- MOD-01 order: > DEL-01-02",
    "- MOD-01 order: DEL-01-01 > DEL-01-02 > DEL-02-01-legacy",  # never a shorter chain
    "- MOD-01 order: DEL-01-01-legacy > DEL-01-02",
    "- MOD-01 order: DEL-01-01 > the rest",
    "- MOD-01 order: the coupled core > DEL-01-02",
    "- MOD-01 order: DEL-01-01 (first) > DEL-01-02",
    "- MOD-01 order: DEL-01-01 > DEL-01-02; DEL-01-02 > DEL-02-01",
    "- MOD-01 order: DEL-01-01 > DEL-01-02, then DEL-02-01",
    "- MOD-01 order: DEL-01-01 --> DEL-01-02",
    "| MOD-01 | order: DEL-01-01 > DEL-01-020x |",
])
def test_xsu_007_a_declared_order_with_a_malformed_element_is_a_warning_and_is_not_read(tmp_path, body) -> None:
    execution_root = build(tmp_path, needs=NO_NEEDS, main=allocation_of(body))

    report = xsu.run(execution_root)

    assert found(report) == [("XSU-007", "WARNING", None)]
    assert report["findings"][0]["path"] == "_Decomposition/DECOMPOSITION.md"
    assert report["findings"][0]["line"] == 5
    assert report["findings"][0]["detail"].startswith("declared order could not be read and was not checked: 'order: ")
    assert report["summary"]["order_chains_read"] == 0
    assert report["summary"]["order_declarations_not_read"] == 1
    assert report["summary"]["order_pairs_checked"] == 0
    cli = subprocess.run([sys.executable, str(TOOL), str(execution_root)], text=True, capture_output=True)
    assert cli.returncode == 0
    assert "  Order declarations not read (invalid element or unsupported separator): 1\n" in cli.stdout
    strict = subprocess.run([sys.executable, str(TOOL), str(execution_root), "--strict"], capture_output=True)
    assert strict.returncode == 1


# An order joined by an arrow instead of > or -> was passed over as prose, so a
# neighbouring order kept the check clean (issue 78). It is now an XSU-007.

def test_xsu_007_an_arrow_order_beside_a_read_order_is_warned_and_not_checked(tmp_path: Path) -> None:
    """The issue's reproduction: without the warning the arrow order went unread with a clean check."""
    main = MAIN_DOCUMENT.replace(
        "- **MOD-01 order:** DEL-01-01 > DEL-01-02 > DEL-02-01",
        "- MOD-01 order: DEL-01-01 > DEL-01-02.\n- MOD-02 order: DEL-01-02 \u2192 DEL-02-01.")
    execution_root = build(tmp_path, needs={**NEEDS, "DEL-02-01": []}, main=main)

    report = xsu.run(execution_root)

    assert found(report) == [("XSU-007", "WARNING", None)]
    assert report["findings"][0]["line"] == 12        # the MOD-02 item
    assert report["findings"][0]["detail"] == (
        "declared order could not be read and was not checked: "
        "'order: DEL-01-02 \u2192 DEL-02-01.'; '\u2192' is not a joiner: write > or ->")
    assert report["summary"]["order_chains_read"] == 1
    assert report["summary"]["order_declarations_not_read"] == 1
    assert report["summary"]["order_pairs_checked"] == 1
    normal = subprocess.run([sys.executable, str(TOOL), str(execution_root)], capture_output=True)
    strict = subprocess.run([sys.executable, str(TOOL), str(execution_root), "--strict"], capture_output=True)
    assert (normal.returncode, strict.returncode) == (0, 1)


@pytest.mark.parametrize("body,arrow", [
    ("- MOD-01 order: DEL-01-01 \u2192 DEL-01-02", "\u2192"),
    ("- MOD-01 order: DEL-01-01\u2192DEL-01-02 \u2192 DEL-02-01", "\u2192"),
    ("- **`MOD-01` order:** `DEL-01-01` \u2192 `DEL-01-02`. Examined against IF-01.", "\u2192"),
    ("- MOD-01 order: DEL-01-01 \u2192 DEL-01-02 (status red \u2192 green).", "\u2192"),  # second review, item 3
    ("| MOD-01 | order: DEL-01-01 \u2192 DEL-01-02 |", "\u2192"),
    ("- MOD-01 order: DEL-01-01 >\n  DEL-01-02 \u2192 DEL-02-01", "\u2192"),       # mixed joiners
    ("- MOD-01 order: DEL-01-01 \u2192 DEL-01-02 > DEL-02-01", "\u2192"),
    ("- MOD-01 order: DEL-01-01 \u2192 DEL-01-02 \u2192 IF-01.", "\u2192"),          # second review: like its > form, not read
])
def test_xsu_007_an_order_joined_by_an_arrow_is_a_warning_that_names_the_arrow(tmp_path, body, arrow) -> None:
    report = xsu.run(build(tmp_path, needs=NO_NEEDS, main=allocation_of(body)))

    assert found(report) == [("XSU-007", "WARNING", None)]
    assert report["findings"][0]["line"] == 5
    assert report["findings"][0]["detail"].endswith(f"; {arrow!r} is not a joiner: write > or ->")
    assert report["summary"]["order_chains_read"] == 0
    assert report["summary"]["order_declarations_not_read"] == 1


@pytest.mark.parametrize("body", [
    "- Data flow, for illustration: DEL-01-01 \u2192 DEL-01-02 \u2192 DEL-02-01",   # not declared as an order
    "- MOD-01 order: the pump package \u2192 the controls",                       # no DeliverableID
    "- MOD-01 order: DEL-01-01 \u2192 IF-01 \u2192 DEL-01-02",                      # not whole DeliverableIDs throughout
    "- MOD-01 order: DEL-01-01, then DEL-01-02. Data flows DEL-01-01 \u2192 DEL-01-02.",  # arrow in a later sentence
    "> - MOD-01 order: DEL-01-01 \u2192 DEL-01-02",
    "```\n- MOD-01 order: DEL-01-01 \u2192 DEL-01-02\n```",
    "### MOD-01 order: DEL-01-01 \u2192 DEL-01-02",
    "MOD-01 order: DEL-01-01 \u2192 DEL-01-02",                                     # prose, not a list item or a cell
])
def test_an_arrow_outside_a_declared_order_of_whole_deliverable_ids_is_not_warned(tmp_path, body) -> None:
    report = xsu.run(build(tmp_path, needs=NO_NEEDS, main=allocation_of(body)))

    assert report["findings"] == []
    assert report["summary"]["order_chains_read"] == 0
    assert report["summary"]["order_declarations_not_read"] == 0


def test_an_arrow_after_a_malformed_chain_does_not_change_its_warning(tmp_path: Path) -> None:
    """Review, item 3: only a separator between the chain's elements is classified."""
    body = "- MOD-01 order: DEL-01-01 > later phase (status red \u2192 green)."

    report = xsu.run(build(tmp_path, needs=NO_NEEDS, main=allocation_of(body)))

    assert found(report) == [("XSU-007", "WARNING", None)]
    assert not report["findings"][0]["detail"].endswith("write > or ->")


@pytest.mark.parametrize("body,expected,chains", [
    # Review, item 2: each declaration in one item is read on its own.
    ("- MOD-01 order: DEL-01-01 \u2192 DEL-01-02; MOD-02 order: DEL-01-02 \u2192 DEL-02-01.",
     ["'order: DEL-01-01 \u2192 DEL-01-02'", "'order: DEL-01-02 \u2192 DEL-02-01.'"], 0),
    ("- MOD-01 order: DEL-01-01 > DEL-01-02; MOD-02 order: DEL-01-02 \u2192 DEL-02-01.",
     ["'order: DEL-01-02 \u2192 DEL-02-01.'"], 1),
])
def test_two_declarations_in_one_item_are_read_separately(tmp_path, body, expected, chains) -> None:
    report = xsu.run(build(tmp_path, needs=NO_NEEDS, main=allocation_of(body)))

    warnings = [f["detail"] for f in report["findings"] if f["code"] == "XSU-007"]
    assert [detail.split("checked: ")[1].split("; '")[0] for detail in warnings] == expected
    assert all(detail.endswith("'\u2192' is not a joiner: write > or ->") for detail in warnings)
    assert report["summary"]["order_chains_read"] == chains
    assert report["summary"]["order_pairs_checked"] == chains


@pytest.mark.parametrize("body", [
    "- MOD-01 is shared by both Packages.\n  MOD-01 order: DEL-01-01 \u2192 DEL-01-02",
    "- MOD-01 is shared by both Packages.\n\n  MOD-01 order: DEL-01-01 \u2192 DEL-01-02.",   # second review
])
def test_a_finding_gives_the_line_on_which_its_item_starts(tmp_path, body) -> None:
    report = xsu.run(build(tmp_path, needs=NO_NEEDS, main=allocation_of(body)))

    assert found(report) == [("XSU-007", "WARNING", None)]
    assert report["findings"][0]["line"] == 5


@pytest.mark.parametrize("body,chains", [
    # Second review: a label naming a Deliverable after the semicolon does not spoil the first order.
    ("- MOD-01 order: DEL-01-01 > DEL-01-02; MOD-02 (DEL-02-01) order: DEL-01-02 > DEL-02-01.", 2),
    # Second review: an escaped backtick is ordinary text, and the order is read as before.
    ("- A literal \\` marker. MOD-01 order: DEL-01-01 > DEL-01-02. See `status`.", 1),
    # The unlabelled second chain still spoils its declaration.
    ("- MOD-01 order: DEL-01-01 > DEL-01-02; DEL-01-02 > DEL-02-01", 0),
])
def test_supported_orders_around_other_text_are_read_as_before(tmp_path, body, chains) -> None:
    report = xsu.run(build(tmp_path, needs=NO_NEEDS, main=allocation_of(body)))

    assert report["summary"]["order_chains_read"] == chains
    assert set(f["code"] for f in report["findings"]) == ({"XSU-005"} if chains else {"XSU-007"})


def test_a_list_item_that_declares_an_order_is_read_even_when_called_an_illustration(tmp_path: Path) -> None:
    """Review, item 1, kept: a declaration in a list item is read as the contract defines it.

    With > the same item is read and checked, so with \u2192 it is warned of. The
    same holds for a declaration in inline code, which only fenced code excludes;
    an illustration is written without "order:" or in a fenced block.
    """
    for template in ("- For illustration only, a possible order: DEL-01-01 {} DEL-01-02.",
                     "- Example syntax: `order: DEL-01-01 {} DEL-01-02`"):
        for joiner, code in (("\u2192", "XSU-007"), (">", "XSU-005")):
            folder = tmp_path / f"{len(template)}-{code}"
            report = xsu.run(build(folder, needs=NO_NEEDS, main=allocation_of(template.format(joiner))))
            assert [f["code"] for f in report["findings"]] == [code]


def test_an_arrow_in_a_later_sentence_leaves_the_declared_order_read(tmp_path: Path) -> None:
    body = "- MOD-01 order: DEL-01-01 > DEL-01-02. Data flows DEL-01-01 \u2192 DEL-02-01."

    report = xsu.run(build(tmp_path, needs=NO_NEEDS, main=allocation_of(body)))

    assert found(report) == [("XSU-005", "ERROR", "DEL-01-02")]
    assert report["summary"]["order_chains_read"] == 1
    assert report["summary"]["order_declarations_not_read"] == 0


def test_xsu_005_a_direct_need_is_read_from_the_later_deliverables_own_file(tmp_path: Path) -> None:
    """The reviewer's case: only the later Deliverable has a file, and it declares the need."""
    main = allocation_of("- MOD-01 order: DEL-01-01 >\n  DEL-01-02")
    execution_root = build(tmp_path, needs={"DEL-01-02": ["DEL-01-01"]}, main=main)
    assert not (execution_root / "PKG-01" / "DEL-01-01" / "deliverable.yaml").exists()

    report = xsu.run(execution_root)

    assert report["findings"] == []
    assert report["summary"]["order_chains_read"] == 1
    assert report["summary"]["order_pairs_checked"] == 1

    # Reach through other needs still uses the graph, and its absence is still an error.
    write_needs(execution_root, "DEL-01-02", ["DEL-02-01"])
    without_reach = xsu.run(execution_root)
    assert found(without_reach, "XSU-005") == [("XSU-005", "ERROR", "DEL-01-02")]
    assert found(without_reach, "XSU-006") == []
    write_needs(execution_root, "DEL-02-01", ["DEL-01-01"])
    with_reach = xsu.run(execution_root)
    assert found(with_reach, "XSU-006") == [("XSU-006", "WARNING", "DEL-01-02")]
    assert found(with_reach, "XSU-005") == []


def test_a_downstream_obligation_does_not_carry_an_order(tmp_path: Path) -> None:
    execution_root = build(tmp_path, needs=NO_NEEDS, main=allocation_of("- MOD-01 order: DEL-01-01 > DEL-01-02"))
    (execution_root / "PKG-01" / "DEL-01-02" / "deliverable.yaml").write_text(
        "id: DEL-01-02\nneeds:\n  - from: external:DEL-01-01\n    direction: downstream\n"
        "    condition: Provide the result.\n")

    assert found(xsu.run(execution_root)) == [("XSU-005", "ERROR", "DEL-01-02")]


def test_scopes_are_reported_as_found_and_not_read_when_the_register_is_absent(tmp_path: Path) -> None:
    """The reviewer's case: no Deliverables.csv, and a scope holding only the word "unparseable"."""
    execution_root = tmp_path / "execution"
    scope = execution_root / "PKG-01" / "DEL-01-01" / "ScopeOfWork.md"
    scope.parent.mkdir(parents=True)
    scope.write_text("unparseable\n")

    report = xsu.run(execution_root)

    assert report["summary"]["scopes_found"] == 1 and report["summary"]["scopes_read"] == 0
    assert report["skipped"][0] == "XSU-001 to XSU-004 (Deliverables.csv absent; no ScopeOfWork.md was read)"
    cli = subprocess.run([sys.executable, str(TOOL), str(execution_root)], text=True, capture_output=True)
    assert cli.returncode == 0
    assert "  ScopeOfWork.md found: 1\n  ScopeOfWork.md read: 0\n" in cli.stdout

    # With the register present the same file is read, and is unusable input.
    write_register(execution_root, REGISTER)
    with pytest.raises(OperationalError, match="ScopeOfWork.md frontmatter unusable"):
        xsu.run(execution_root)


def test_without_pyyaml_the_tool_exits_2_and_compares_nothing(tmp_path: Path) -> None:
    """Usage contract: the stated failure when the one dependency beyond Python is missing."""
    execution_root = build(tmp_path)
    stub = tmp_path / "stub"
    stub.mkdir()
    (stub / "yaml.py").write_text('raise ImportError("No module named yaml")\n')

    result = subprocess.run([sys.executable, str(TOOL), str(execution_root)], text=True,
                            capture_output=True, env={"PYTHONPATH": str(stub), "PATH": ""})

    assert result.returncode == 2
    assert result.stdout == ""
    assert result.stderr.startswith("ERROR: tools.deliverables reader unavailable (PyYAML required)")


def test_report_that_cannot_be_written_is_exit_2_with_one_line(tmp_path: Path) -> None:
    """Usage contract: the report file and its missing parent directories are the only writes."""
    execution_root = build(tmp_path)
    target = tmp_path / "a-directory"
    target.mkdir()
    (target / "report.json").write_text("{}")

    def cli(*args):
        return subprocess.run([sys.executable, str(TOOL), str(execution_root), *map(str, args)],
                              text=True, capture_output=True)

    for unwritable in (target, target / "report.json" / "under-a-file"):
        failed = cli("--json", unwritable)
        assert failed.returncode == 2, failed.stderr
        assert failed.stderr.startswith(f"ERROR: report not written: {unwritable}: ")
        assert failed.stderr.count("\n") == 1 and "Traceback" not in failed.stderr

    nested = tmp_path / "new" / "folders" / "report.json"
    assert cli("--json", nested).returncode == 0
    assert json.loads(nested.read_text())["tool"] == "validate_setup_crosschecks.py"


def cli_report(root: Path, *options: str, expected_exit: int = 0) -> tuple[str, dict]:
    """Exercise both reports a caller can deliver to a recipient."""
    output = root.parent / "setup.json"
    result = subprocess.run([sys.executable, str(TOOL), str(root), "--json", str(output), *options],
                            text=True, capture_output=True)
    assert result.returncode == expected_exit, result.stdout + result.stderr
    return result.stdout, json.loads(output.read_text())


@pytest.mark.parametrize("unread", [0, 1])
@pytest.mark.parametrize("withhold", [False, True])
def test_v2_swap_the_unread_allocation_order_with_equal_totals(tmp_path, unread, withhold) -> None:
    """The two Allocation pairs must remain identifiable even with findings suppressed."""
    pairs = [("DEL-03-03", "DEL-01-01"), ("DEL-03-04", "DEL-03-05")]
    root = tmp_path / "execution"
    register = {}
    lines = []
    for i, (earlier, later) in enumerate(pairs):
        for identifier in (earlier, later):
            package = "PKG-" + identifier.split("-")[1]
            register[identifier] = (package, "SOW-001", "OBJ-001", "TBD")
            write_scope(root, identifier, package, "SOW-001", "OBJ-001")
        write_needs(root, earlier, [])
        write_needs(root, later, [] if withhold and i == unread else [earlier])
        lines.append(f"| MOD-0{6 if i == 0 else 9} | order: {earlier} {'⇒' if i == unread else '>'} {later} |")
    write_register(root, register)
    main = root / "_Decomposition" / "DECOMPOSITION.md"
    main.write_text(allocation_of("\n".join(lines)))

    stdout, report = cli_report(root, "--max-per-code", "0")
    assert report["findings_by_code"] == {"XSU-007": 1}
    assert report["summary"]["order_pairs_checked"] == 1
    assert report["summary"]["order_declarations_not_read"] == 1
    orders = report["coverage"]["orders"]
    assert "Order declarations not read (invalid element or unsupported separator): 1" in stdout
    missed, checked = orders[unread], orders[1 - unread]
    assert missed["status"] == "unread" and missed["ids"] == list(pairs[unread])
    assert missed["pairs"] == [] and missed["separator"] == "⇒"
    assert checked["status"] == "read"
    earlier, later = pairs[1 - unread]
    declaration = f"PKG-{later[4:6]}/{later}/deliverable.yaml"
    assert checked["pairs"] == [{"earlier": earlier, "later": later, "compared": True,
                                "result": "direct", "declaration": declaration, "need_indices": [0]}]
    assert f"{earlier} > {later} — compared (direct) {declaration}#needs[0]" in stdout
    assert f"SKIPPED (unread) _Decomposition/DECOMPOSITION.md:{5 + unread} — order: " + (
        " ⇒ ".join(pairs[unread])) in stdout
    assert " > ".join(pairs[unread]) + " — compared" not in stdout
    assert bool(report["coverage"]["declarations"][pairs[unread][1]]["needs"]) == (not withhold)


@pytest.mark.parametrize("separator", ["⇒", "⟹", "➜", "↦", "=>", "⇢"])
@pytest.mark.parametrize("template", [
    "- order: DEL-01-01{}DEL-01-02 > DEL-02-01",
    "- **order:** `DEL-01-01` ->\n  `DEL-01-02` {} `DEL-02-01`.",
    "- order: `DEL-01-01` `{}` `DEL-01-02` > DEL-02-01",
])
def test_an_unsupported_symbol_invalidates_the_entire_order(tmp_path, separator, template) -> None:
    root = build(tmp_path, needs=NO_NEEDS, main=allocation_of(template.format(separator)))
    report = xsu.run(root)
    assert found(report) == [("XSU-007", "WARNING", None)]
    assert f"{separator!r} is not a joiner: write > or ->" in report["findings"][0]["detail"]
    assert report["summary"]["order_pairs_checked"] == 0
    order, = report["coverage"]["orders"]
    assert order["status"] == "unread" and order["pairs"] == []
    assert order["ids"] == ["DEL-01-01", "DEL-01-02", "DEL-02-01"]


def test_whole_ids_without_a_joiner_are_unread(tmp_path) -> None:
    root = build(tmp_path, main=allocation_of("- order: DEL-01-01 DEL-01-02"))
    report = xsu.run(root)
    assert report["summary"]["order_pairs_checked"] == 0
    assert found(report) == [("XSU-007", "WARNING", None)]
    assert "missing joiner" in report["findings"][0]["detail"]


def test_v2_no_order_prose_unread_and_unavailable_all_have_distinct_reports(tmp_path) -> None:
    root = build(tmp_path, main=allocation_of("- Data flow: DEL-01-01 ⇒ DEL-01-02"))
    stdout, report = cli_report(root)
    assert report["coverage"]["orders"] == [] and "No order declared" in stdout

    main = root / "_Decomposition" / "DECOMPOSITION.md"
    main.write_text(allocation_of("- order: DEL-01-01 before DEL-01-02. Status red ⇒ green."))
    stdout, report = cli_report(root, "--strict")
    assert report["coverage"]["orders"][0]["status"] == "prose" and "SKIPPED (prose)" in stdout
    assert report["findings"] == [] and report["summary"]["order_pairs_checked"] == 0

    main.write_text(allocation_of("- order: DEL-01-01 ⇒ DEL-01-02."))
    stdout, report = cli_report(root, "--strict", expected_exit=1)
    assert report["coverage"]["orders"][0]["status"] == "unread" and "SKIPPED (unread)" in stdout
    assert "WARNING XSU-007" in stdout and report["summary"]["order_pairs_checked"] == 0

    main.unlink()
    stdout, report = cli_report(root)
    assert report["coverage"]["orders"] is None and "SKIPPED: XSU-005 to XSU-007" in stdout


def test_v2_pair_provenance_and_missing_need_vs_missing_receiver(tmp_path) -> None:
    root = build(tmp_path, needs={**NEEDS, "DEL-01-02": ["DEL-01-01", "unknown", "DEL-01-01"]})
    stdout, report = cli_report(root)
    order, = report["coverage"]["orders"]
    assert order["line"] == 11 and order["path"] == "_Decomposition/DECOMPOSITION.md"
    assert [pair["result"] for pair in order["pairs"]] == ["direct", "direct"]
    assert order["pairs"][0]["need_indices"] == [0, 2]
    assert "DEL-01-01 > DEL-01-02 — compared (direct)" in stdout
    assert "DEL-01-02 > DEL-02-01 — compared (direct)" in stdout

    receiver = write_needs(root, "DEL-02-01", [])
    stdout, report = cli_report(root, expected_exit=1)
    last = report["coverage"]["orders"][0]["pairs"][1]
    assert last["compared"] and last["result"] == "missing_need"
    assert "DEL-01-02 > DEL-02-01 — compared (missing need)" in stdout
    assert "ERROR XSU-005" in stdout and "no needs declared" in stdout

    receiver.unlink()
    stdout, report = cli_report(root)
    last = report["coverage"]["orders"][0]["pairs"][1]
    assert not last["compared"] and last["result"] == "missing_declaration"
    assert "DEL-01-02 > DEL-02-01 — SKIPPED (missing declaration)" in stdout
    assert "No deliverable.yaml for DEL-02-01" in stdout and report["findings"] == []


def test_repeated_and_self_pairs_are_distinct_from_indirect_and_unread_orders(tmp_path) -> None:
    body = ("- order: DEL-01-01 > DEL-01-01 > DEL-02-01 (status red ⇒ green).\n"
            "- order: DEL-01-01 -> DEL-02-01; order: DEL-01-01 ⇒ DEL-01-02.")
    root = build(tmp_path, main=allocation_of(body))
    stdout, report = cli_report(root)
    assert report["summary"]["order_pairs_checked"] == 1
    assert report["findings_by_code"] == {"XSU-006": 1, "XSU-007": 1}
    orders = report["coverage"]["orders"]
    assert [(pair["result"], pair["compared"]) for order in orders for pair in order["pairs"]] == [
        ("self", False), ("indirect", True), ("duplicate", False)]
    assert "compared (indirect)" in stdout and "SKIPPED (duplicate)" in stdout and "SKIPPED (self)" in stdout


def test_phase_comparisons_and_exclusions_keep_sources_even_when_register_disappears(tmp_path) -> None:
    register = {**REGISTER, "DEL-02-01": ("PKG-02", "SOW-004", "OBJ-002", "after approval")}
    needs = {**NEEDS, "DEL-01-02": ["DEL-01-01", "DEL-02-01", "DEL-09-09", "unknown", "external:lab"]}
    root = build(tmp_path, register=register, needs=needs)
    stdout, report = cli_report(root)
    coverage = report["coverage"]
    assert coverage["register_ids"] == list(register)
    assert [row["id"] for row in coverage["scopes"] if row["row_found"]] == list(register)
    declaration = coverage["declarations"]["DEL-01-02"]
    assert declaration["path"] == "PKG-01/DEL-01-02/deliverable.yaml"
    entries = declaration["needs"]
    assert [row["from"] for row in entries] == needs["DEL-01-02"]
    assert [row["compared"] for row in entries] == [True, False, False, False, False]
    assert [row["reason"] for row in entries[1:]] == [
        "source has no numeric PhaseHint", "source has no register row", "unknown source", "non-deliverable source"]
    assert "phases compared (consumer 2, source 1) — needs [0] DEL-01-01" in stdout
    assert "phase SKIPPED (source has no numeric PhaseHint) — needs [1] DEL-02-01" in stdout
    assert "phase SKIPPED (unknown source) — needs [3] unknown" in stdout

    (root / "_Decomposition" / "Deliverables.csv").unlink()
    stdout, report = cli_report(root)
    coverage = report["coverage"]
    assert coverage["register_ids"] is None and all(row["id"] is None for row in coverage["scopes"])
    entries = coverage["declarations"]["DEL-01-02"]["needs"]
    assert not any(row["compared"] for row in entries)
    assert entries[0]["reason"] == "Deliverables.csv absent"
    assert "SKIPPED (register absent)" in stdout and "phases compared" not in stdout
    assert report["summary"]["order_pairs_checked"] == 2
