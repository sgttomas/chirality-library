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
    disguised_cmds = (
        "ruff check .",
        "python3 -I -m unittest",
        "python3.13 -m unittest",
        "/usr/bin/python3 -B -c 'assert 1'",
        "git diff --check",
        "mypy .",
        "shellcheck script.sh",
        "env FOO=1 ruff check .",
        "env -S 'ruff check .'",
        "bash -c 'mypy .'",
        "echo $(python3 -c 'print(1)')",
        "echo `mypy .`",
        "out=`git diff --check`",
        "while ruff check .; do break; done",
        "until mypy .; do break; done",
        "timeout 600 pytest",
        "nice -n 5 pytest",
        "stdbuf -oL pytest",
        "xargs ruff check < files.txt",
        "eval 'ruff check .'",
        "find . -exec ruff check {} +",
        "uv run pytest",
        "pipx run ruff check .",
        "coverage run -m pytest",
        "npm test",
        "pip check",
        "./scripts/check.sh",
        "source ./scripts/check.sh",
        ". ./scripts/check.sh",
    )
    for idx, cmd in enumerate(disguised_cmds):
        wf = _write(
            tmp_path,
            f"disguised-{idx}.yml",
            "name: example\n"
            "on: [push]\n"
            "jobs:\n"
            "  checks:\n"
            "    runs-on: ubuntu-latest\n"
            "    steps:\n"
            "      # Setup: install dependencies\n"
            f"      - name: Case {idx}\n"
            "        run: |\n"
            f"          {cmd}\n",
        )
        rep = check_workflow_file(wf)
        assert [f["code"] for f in rep["findings"]] == ["SETUP_ON_CHECK_STEP"], f"failed to reject: {cmd}"


def test_heredoc_parsing_ignores_arithmetic_quotes_and_herestrings(tmp_path: Path):
    multiline_cases = (
        "echo $((1<<2))\npytest -q",
        'echo "use a <<END here"\nruff check .',
        "pip install ruff && echo hi <<< x\nmypy .",
        "cat <<UNCLOSED\necho hi",
    )
    for idx, body in enumerate(multiline_cases):
        indented = "\n".join(f"          {ln}" for ln in body.splitlines())
        wf = _write(
            tmp_path,
            f"heredoc-{idx}.yml",
            "name: example\n"
            "on: [push]\n"
            "jobs:\n"
            "  checks:\n"
            "    runs-on: ubuntu-latest\n"
            "    steps:\n"
            "      # Setup: install dependencies\n"
            f"      - name: Case {idx}\n"
            "        run: |\n"
            f"{indented}\n",
        )
        rep = check_workflow_file(wf)
        assert [f["code"] for f in rep["findings"]] == ["SETUP_ON_CHECK_STEP"], f"failed on: {body!r}"


def test_accepts_pip_installing_check_packages_and_shell_comments_under_setup(tmp_path: Path):
    wf = _write(
        tmp_path,
        "setup-ok.yml",
        "name: example\n"
        "on: [push]\n"
        "jobs:\n"
        "  checks:\n"
        "    runs-on: ubuntu-latest\n"
        "    steps:\n"
        "      # Setup: install linter and test packages\n"
        "      - name: Install tools\n"
        "        run: |\n"
        "          # Installed for later ruff check . and pytest steps.\n"
        "          # Also ignore $(ruff check .) inside comments.\n"
        "          python3 -m pip install \\\n"
        "            ruff pytest\n",
    )
    rep = check_workflow_file(wf)
    assert rep["findings"] == []
    assert rep["setup"] == 1


def test_rejects_block_scalar_comment_bleed_onto_next_step(tmp_path: Path):
    wf = _write(
        tmp_path,
        "bleed.yml",
        "name: example\n"
        "on: [push]\n"
        "jobs:\n"
        "  checks:\n"
        "    runs-on: ubuntu-latest\n"
        "    steps:\n"
        "      # Warrant: tests\n"
        "      - run: |\n"
        "          echo ok\n"
        "          # Warrant: lint\n"
        "      - run: ruff check .\n",
    )
    rep = check_workflow_file(wf)
    assert rep["warranted"] == 1
    assert [f["code"] for f in rep["findings"]] == ["MISSING_WARRANT"]
    assert rep["findings"][0]["line"] == 11


def test_evaluates_yaml_alias_step_at_alias_position(tmp_path: Path):
    unwarranted_alias = _write(
        tmp_path,
        "alias-missing.yml",
        "name: example\n"
        "on: [push]\n"
        "jobs:\n"
        "  checks:\n"
        "    runs-on: ubuntu-latest\n"
        "    steps:\n"
        "      # Warrant: lint\n"
        "      - &lint\n"
        "        run: ruff check .\n"
        "      - *lint\n",
    )
    rep = check_workflow_file(unwarranted_alias)
    assert rep["warranted"] == 1
    assert [f["code"] for f in rep["findings"]] == ["MISSING_WARRANT"]
    assert rep["findings"][0]["line"] == 10

    setup_alias = _write(
        tmp_path,
        "alias-setup.yml",
        "name: example\n"
        "on: [push]\n"
        "jobs:\n"
        "  checks:\n"
        "    runs-on: ubuntu-latest\n"
        "    steps:\n"
        "      # Warrant: lint\n"
        "      - &lint\n"
        "        run: ruff check .\n"
        "      # Setup: pretend alias is setup\n"
        "      - *lint\n",
    )
    rep2 = check_workflow_file(setup_alias)
    assert rep2["warranted"] == 1
    assert [f["code"] for f in rep2["findings"]] == ["SETUP_ON_CHECK_STEP"]
    assert rep2["findings"][0]["line"] == 11


def test_rejects_nested_duplicate_yaml_keys(tmp_path: Path):
    wf = _write(
        tmp_path,
        "nested-dup.yml",
        "name: example\n"
        "on: [push]\n"
        "jobs:\n"
        "  checks:\n"
        "    runs-on: ubuntu-latest\n"
        "    steps:\n"
        "      # Warrant: lint\n"
        "      - run: ruff check .\n"
        "        env:\n"
        "          A: 1\n"
        "          A: 2\n",
    )
    assert main([str(wf)]) == 2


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
