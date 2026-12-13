"""Tests for CI workflow step `# Warrant:` / `# Setup:` enforcement."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

from tools.validation.validate_ci_warrants import check_workflow_file, main

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "tools/validation/validate_ci_warrants.py"


def _write(tmp_path: Path, name: str, content: str) -> Path:
    p = tmp_path / name
    p.write_text(content, encoding="utf-8")
    return p


def test_real_repository_workflows_pass():
    proc = subprocess.run(
        [sys.executable, str(SCRIPT), "--json"],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    data = json.loads(proc.stdout)
    assert data["ok"] is True
    assert data["workflows"] == 3
    assert data["warranted"] >= 15
    assert data["findings"] == []


def test_accepts_warrant_and_plumbing_setup(tmp_path: Path):
    wf = _write(tmp_path, "ok.yml", """\
name: example
on: [push]
jobs:
  checks:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      # Setup: install package dependencies for checks.
      - name: Install deps
        run: python3 -m pip install --quiet .
      # Warrant: AGENTS.md — enforce execution boundary.
      - name: Check boundary
        run: python3 tools/validation/check_execution_boundary.py
""")
    rep = check_workflow_file(wf)
    assert rep["findings"] == []
    assert rep["run_steps"] == 2
    assert rep["warranted"] == 1
    assert rep["setup"] == 1


def test_rejects_missing_warrant(tmp_path: Path):
    wf = _write(tmp_path, "missing.yml", """\
name: example
on: [push]
jobs:
  checks:
    runs-on: ubuntu-latest
    steps:
      - name: Unwarranted check
        run: python3 tools/validation/check_execution_boundary.py
""")
    rep = check_workflow_file(wf)
    assert len(rep["findings"]) == 1
    assert rep["findings"][0]["code"] == "MISSING_WARRANT"


def test_rejects_warrant_separated_by_blank_line(tmp_path: Path):
    wf = _write(tmp_path, "blank.yml", """\
name: example
on: [push]
jobs:
  checks:
    runs-on: ubuntu-latest
    steps:
      # Warrant: detached by blank line.

      - name: Detached step
        run: echo ok
""")
    rep = check_workflow_file(wf)
    assert len(rep["findings"]) == 1
    assert rep["findings"][0]["code"] == "MISSING_WARRANT"


def test_rejects_empty_warrant_or_setup(tmp_path: Path):
    wf = _write(
        tmp_path,
        "empty.yml",
        "name: example\n"
        "on: [push]\n"
        "jobs:\n"
        "  checks:\n"
        "    runs-on: ubuntu-latest\n"
        "    steps:\n"
        "      # Warrant:\n"
        "      - name: Empty warrant\n"
        "        run: echo ok\n"
        "      # Setup:   \n"
        "      - name: Empty setup\n"
        "        run: python3 -m pip install .\n",
    )
    rep = check_workflow_file(wf)
    assert [f["code"] for f in rep["findings"]] == ["EMPTY_WARRANT", "EMPTY_SETUP"]


def test_rejects_setup_disguising_a_check_step(tmp_path: Path):
    wf = _write(tmp_path, "disguised.yml", """\
name: example
on: [push]
jobs:
  checks:
    runs-on: ubuntu-latest
    steps:
      # Setup: pretending ruff is setup.
      - name: Install and lint
        run: ruff check .
""")
    rep = check_workflow_file(wf)
    assert len(rep["findings"]) == 1
    assert rep["findings"][0]["code"] == "SETUP_ON_CHECK_STEP"


def test_rejects_both_warrant_and_setup(tmp_path: Path):
    wf = _write(tmp_path, "both.yml", """\
name: example
on: [push]
jobs:
  checks:
    runs-on: ubuntu-latest
    steps:
      # Warrant: something
      # Setup: something else
      - name: Ambiguous
        run: echo ok
""")
    rep = check_workflow_file(wf)
    assert len(rep["findings"]) == 1
    assert rep["findings"][0]["code"] == "AMBIGUOUS_ANNOTATION"


def test_handles_unnamed_run_step_and_bare_dash_item(tmp_path: Path):
    wf = _write(tmp_path, "bare.yml", """\
name: example
on: [push]
jobs:
  checks:
    runs-on: ubuntu-latest
    steps:
      # Warrant: verify bare-dash item association.
      -
        run: echo ok
      - run: echo missing
""")
    rep = check_workflow_file(wf)
    assert rep["warranted"] == 1
    assert len(rep["findings"]) == 1
    assert rep["findings"][0]["code"] == "MISSING_WARRANT"


def test_exits_2_on_missing_malformed_or_zero_run_workflow(tmp_path: Path):
    assert main([str(tmp_path / "absent.yml")]) == 2

    empty_runs = _write(tmp_path, "noruns.yml", """\
name: example
on: [push]
jobs:
  checks:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
""")
    assert main([str(empty_runs)]) == 2

    dup_keys = _write(tmp_path, "dup.yml", """\
name: example
on: [push]
jobs:
  checks:
    runs-on: ubuntu-latest
    steps:
      # Warrant: first
      - name: Dup
        run: echo 1
        run: echo 2
""")
    assert main([str(dup_keys)]) == 2
