"""Exercise the data application handoff from a relocated closure."""
from __future__ import annotations

import hashlib
from pathlib import Path
import shutil
import subprocess
import sys

import pytest
import yaml


PACKAGE = Path(__file__).resolve().parents[2] / "skills/data-app-spec"


def freeze(root, member, out):
    return subprocess.run(
        [sys.executable, "-IB", PACKAGE / "tools/freeze_candidate.py",
         "--spec", root / "source.yaml", "--root", root, "--out", out,
         "--member", str(member) + "=normative"],
        text=True, capture_output=True,
    )


@pytest.fixture
def closure(tmp_path):
    root = tmp_path / "closure"
    root.mkdir()
    shutil.copyfile(PACKAGE / "examples/gw-review.appspec.yaml", root / "source.yaml")
    return root


@pytest.mark.parametrize("kind", ["outside", "relative", "linked", "output"])
def test_nonportable_candidate_refused_before_writing(closure, kind):
    original = closure.parent / "outside.txt"
    original.write_text("test resource")
    member = original
    out = closure / "candidate"
    if kind == "relative":
        member = "../outside.txt"
    elif kind == "linked":
        member = closure / "alias.txt"
        member.symlink_to(original)
    elif kind == "output":
        member = "source.yaml"
        out = closure.parent / "candidate"
    result = freeze(closure, member, out)
    assert result.returncode == 2 and "closure root" in result.stderr
    assert not out.exists()
    assert original.read_text() == "test resource"


@pytest.mark.parametrize("member", [Path("data/observations, station 1.csv"), Path("no"), Path("2026-12-14")])
def test_relocated_candidate_is_self_contained_without_the_author_tree(closure, member):
    (closure / member).parent.mkdir(exist_ok=True)
    (closure / member).write_text("station,value\n1,0\n")
    result = freeze(closure, member, closure / "candidate")
    assert result.returncode == 0, result.stderr
    moved = closure.rename(closure.with_name("relocated"))
    lock = yaml.safe_load((moved / "candidate/appspec.lock").read_text())
    assert lock["spec"] == "candidate/appspec.json"
    assert {row["path"] for row in lock["members"]} == {lock["spec"], "source.yaml", member.as_posix()}
    assert isinstance(lock["created"], str)
    for row in lock["members"]:
        path = Path(row["path"])
        assert not path.is_absolute() and ".." not in path.parts
        data = (moved / path).read_bytes()
        assert len(data) == row["size_bytes"]
        assert hashlib.sha256(data).hexdigest() == row["sha256"]
    assert "NOT BUILDABLE" in (moved / "candidate/validation.txt").read_text()


@pytest.mark.parametrize("paths", [
    ("./source.yaml",),
    ("Source.yaml",),
    ("café.csv", "cafe\u0301.csv"),
])
def test_members_file_cannot_alias_a_locked_destination(closure, paths):
    out = closure / "candidate"
    members = closure / "members.txt"
    for name in paths:
        if not (closure / name).exists():
            (closure / name).write_text("data")
    members.write_text("".join(f"{name} normative\n" for name in paths), encoding="utf-8")
    result = subprocess.run(
        [sys.executable, "-IB", PACKAGE / "tools/freeze_candidate.py",
         "--spec", closure / "source.yaml", "--root", closure, "--out", out,
         "--members-file", members], text=True, capture_output=True,
    )
    assert result.returncode == 2 and "duplicate" in result.stderr
    assert not out.exists()


@pytest.mark.parametrize("entry", ["check_design.py", "freeze_candidate.py", "test_check_design.py"])
def test_sibling_checks_read_the_reviewed_sources_even_with_a_warm_cache(tmp_path, entry):
    """IF-10. A valid Python cache must never supply the package's checked calculations."""
    tools = tmp_path / "tools"
    shutil.copytree(PACKAGE / "tools", tools, ignore=shutil.ignore_patterns("__pycache__"))
    # Prepare ordinary, current caches with the same isolated interpreter used below.
    subprocess.run([sys.executable, "-I", "-m", "compileall", "-q", str(tools)], check=True)
    assert list((tools / "__pycache__").glob("check_spec.*.pyc"))
    probe = """
from pathlib import Path
import runpy
import sys

tools = Path.cwd()
opened = []
def observe(event, args):
    if event == "open" and isinstance(args[0], str):
        p = Path(args[0]).absolute()
        if p.is_relative_to(tools):
            opened.append(p.relative_to(tools))

sys.addaudithook(observe)
entry = sys.argv[1]
module = runpy.run_path(str(tools / entry))
if entry == "freeze_candidate.py":
    module["load_check_spec"]()
assert Path("check_spec.py") in opened, opened
if entry == "test_check_design.py":
    assert Path("check_design.py") in opened, opened
assert not any(p.suffix == ".pyc" for p in opened), opened
"""
    subprocess.run([sys.executable, "-I", "-c", probe, entry], cwd=tools, check=True)
