"""Tests for Python comment-hygiene validator (`validate_python_comments.py`)."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

from tools.validation.validate_python_comments import main, scan_python_bytes

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "tools/validation/validate_python_comments.py"
EMPTY_TREE = "4b825dc642cb6eb9a060e54bf8d69288fbee4904"


def _git(repo: Path, *args: str) -> str:
    proc = subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True, text=True)
    return proc.stdout.strip()


def _init_repo(tmp_path: Path) -> Path:
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-b", "main")
    _git(repo, "config", "user.email", "test@example.com")
    _git(repo, "config", "user.name", "Test")
    return repo


def test_blocks_deferral_markers_in_comments():
    for marker in ("TODO", "FIXME", "HACK", "XXX", "WORKAROUND", "DEPRECATED", "todo", "workaround"):
        src = f"x = 1  # {marker}: clean later\n".encode("utf-8")
        findings = scan_python_bytes("sample.py", src)
        assert len(findings) == 1, f"expected finding for {marker}"
        assert findings[0]["rule"] == "deferral-marker"


def test_blocks_pr_and_review_round_graffiti():
    cases = (
        "# Fixed in PR #42 after review.\n",
        "# See pull request 72 for rationale.\n",
        "# Added for pull request #15.\n",
        "# Review round 2 repair.\n",
        "# Round 1 finding fix.\n",
    )
    for line in cases:
        findings = scan_python_bytes("sample.py", line.encode("utf-8"))
        assert len(findings) == 1, f"expected finding for {line!r}"
        assert findings[0]["rule"] == "workflow-graffiti"


def test_ignores_strings_docstrings_and_domain_id_comments():
    src = (
        '"""Docstring mentioning TODO, FIXME, PR #99, and Round 2."""\n'
        'MSG = "# WORKAROUND: not a comment; pull request #12"\n'
        "# `DEL-02-01` through `DEL-02-07` and SOW-001 syntax example.\n"
        "# Non-obvious OS invariant: open O_NONBLOCK before stat.\n"
        "from mod import fn  # type: ignore[import-not-found]\n"
        "x = 1  # noqa: E402\n"
    ).encode("utf-8")
    assert scan_python_bytes("clean.py", src) == []


def test_fails_closed_on_unparseable_python():
    for bad_src in (
        b"def broken(:\n    x = 'unterminated\n",
        b"x =\n",
        b"if True print(1)\n",
    ):
        findings = scan_python_bytes("broken.py", bad_src)
        assert len(findings) == 1, f"expected failure for {bad_src!r}"
        assert findings[0]["rule"] == "unparseable-python"


def test_git_diff_mode_and_bad_ref_fail_closed(tmp_path: Path):
    repo = _init_repo(tmp_path)
    (repo / "clean.py").write_text("x = 1  # ordinary invariant\n", encoding="utf-8")
    _git(repo, "add", "clean.py")
    _git(repo, "commit", "-m", "base")
    base = _git(repo, "rev-parse", "HEAD")

    (repo / "dirty.py").write_text("y = 2  # " + "TO" + "DO: revisit\n", encoding="utf-8")
    _git(repo, "add", "dirty.py")
    _git(repo, "commit", "-m", "add dirty")

    proc = subprocess.run(
        [sys.executable, str(SCRIPT), "--repo", str(repo), "--base", base, "--head", "HEAD", "--json"],
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 1
    payload = json.loads(proc.stdout)
    assert payload["ok"] is False
    assert payload["files_scanned"] == 1
    assert payload["findings"][0]["path"] == "dirty.py"
    assert payload["findings"][0]["rule"] == "deferral-marker"

    bad = subprocess.run(
        [sys.executable, str(SCRIPT), "--repo", str(repo), "--base", "nonexistent-ref", "--head", "HEAD"],
        capture_output=True,
        text=True,
    )
    assert bad.returncode == 2

    absent_repo = subprocess.run(
        [sys.executable, str(SCRIPT), "--repo", str(tmp_path / "absent"), "--base", "HEAD"],
        capture_output=True,
        text=True,
    )
    assert absent_repo.returncode == 2
    assert "ERROR:" in absent_repo.stderr


def test_paths_mode_and_missing_file(tmp_path: Path):
    good = tmp_path / "good.py"
    good.write_text("# Clean comment referencing DEL-01-01.\nx = 1\n", encoding="utf-8")
    assert main(["--paths", str(good)]) == 0
    assert main(["--paths", str(tmp_path / "missing.py")]) == 2


def test_whole_library_tree_passes():
    # Walk all maintained Python surfaces from disk so this test runs in extracted archives without .git.
    py_files = sorted(
        str(p.relative_to(REPO_ROOT))
        for root in ("tools", "docs", "workflows")
        if (REPO_ROOT / root).is_dir()
        for p in (REPO_ROOT / root).rglob("*.py")
        if "__pycache__" not in p.parts
    )
    assert {
        "docs/alignment-manual/render_manual.py",
        "tools/validation/validate_python_comments.py",
        "workflows/data-app-spec/tools/check_spec.py",
    } <= set(py_files)
    if (REPO_ROOT / ".git").exists():
        tracked = _git(REPO_ROOT, "ls-files", "-z", "--", "*.py").rstrip("\0").split("\0")
        assert set(tracked) <= set(py_files)
    proc = subprocess.run(
        [sys.executable, str(SCRIPT), "--paths", *py_files, "--json"],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    payload = json.loads(proc.stdout)
    assert payload["ok"] is True
    assert payload["files_scanned"] == len(py_files)
    assert payload["findings"] == []
