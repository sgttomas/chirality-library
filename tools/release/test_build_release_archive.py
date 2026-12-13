"""Tests for tools/release/build_release_archive.py (DEL-05-01 AC-003 / VER-003)."""

from __future__ import annotations

import gzip
import io
import json
import os
import subprocess
import sys
import tarfile
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
import build_release_archive as archive_tool

SCRIPT = Path(__file__).resolve().parent / "build_release_archive.py"


def _git(repo: Path, *args: str) -> str:
    proc = subprocess.run(
        ["git", "-C", str(repo), *args],
        capture_output=True,
        text=True,
        check=True,
    )
    return proc.stdout.strip()


def _init_sample_repo(root: Path) -> tuple[Path, str]:
    repo = root / "repo"
    repo.mkdir()
    _git(repo, "init", "-b", "main")
    _git(repo, "config", "user.email", "test@example.com")
    _git(repo, "config", "user.name", "Test Author")

    (repo / "LICENSE.md").write_text("MIT License\n", encoding="utf-8")
    (repo / "README.md").write_text("# Sample\n", encoding="utf-8")
    (repo / "empty.txt").write_bytes(b"")
    (repo / "sub" / "nested").mkdir(parents=True)
    (repo / "sub" / "nested" / "data.bin").write_bytes(bytes(range(256)))

    script = repo / "sub" / "run.sh"
    script.write_text("#!/bin/sh\necho ok\n", encoding="utf-8")
    script.chmod(0o755)

    os.symlink("README.md", repo / "LINK.md")

    _git(repo, "add", ".")
    _git(repo, "commit", "-m", "Initial commit")
    commit = _git(repo, "rev-parse", "HEAD")
    return repo, commit


def _rewrite_tar_gz(src: Path, dst: Path, mutate) -> None:
    """Copy a tar.gz preserving its PAX global header while mutating entries."""
    with gzip.open(src, "rb") as raw_in:
        raw_tar = raw_in.read()

    # Keep the leading pax_global_header (1024 bytes written by git archive) if present.
    pax_prefix = b""
    with tarfile.open(fileobj=io.BytesIO(raw_tar), mode="r:") as probe:
        pax_headers = dict(probe.pax_headers)
    if pax_headers:
        pax_prefix = raw_tar[:1024]

    out_buf = io.BytesIO()
    with tarfile.open(fileobj=io.BytesIO(raw_tar), mode="r:") as src_tar:
        with tarfile.open(fileobj=out_buf, mode="w:", format=tarfile.PAX_FORMAT) as dst_tar:
            mutate(src_tar, dst_tar)

    body = out_buf.getvalue()
    with gzip.open(dst, "wb") as gz_out:
        if pax_prefix:
            gz_out.write(pax_prefix)
        gz_out.write(body)


def test_build_and_verify_passes_with_exact_modes_and_checksum(tmp_path):
    repo, commit = _init_sample_repo(tmp_path)
    out = tmp_path / "dist" / "chirality-library-1.2.3.tar.gz"
    sha_file = tmp_path / "dist" / "chirality-library-1.2.3.tar.gz.sha256"

    # Dirty working tree and untracked file must never enter the archive.
    (repo / "README.md").write_text("# DIRTY WORKING TREE\n", encoding="utf-8")
    (repo / "untracked.secret").write_text("do not archive\n", encoding="utf-8")

    rc = archive_tool.main(
        [
            "--repo", str(repo),
            "--rev", "HEAD",
            "--version", "1.2.3",
            "--output", str(out),
            "--checksum-output", str(sha_file),
            "--json",
        ]
    )
    assert rc == 0
    assert out.is_file()
    assert sha_file.is_file()

    # Check mode on every member directly.
    with tarfile.open(out, "r:gz") as tar:
        modes = {m.name.rstrip("/"): (m.type, m.mode & 0o7777) for m in tar.getmembers()}
    assert modes["chirality-library-1.2.3"] == (tarfile.DIRTYPE, 0o755)
    assert modes["chirality-library-1.2.3/sub"] == (tarfile.DIRTYPE, 0o755)
    assert modes["chirality-library-1.2.3/README.md"] == (tarfile.REGTYPE, 0o644)
    assert modes["chirality-library-1.2.3/sub/run.sh"] == (tarfile.REGTYPE, 0o755)

    # Check mode verifies cleanly with checksum file and inferred prefix.
    check_proc = subprocess.run(
        [
            sys.executable, str(SCRIPT),
            "--repo", str(repo),
            "--rev", commit,
            "--check", str(out),
            "--checksum-file", str(sha_file),
            "--json",
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    assert check_proc.returncode == 0, check_proc.stderr
    payload = json.loads(check_proc.stdout)
    assert payload["ok"] is True
    assert payload["commit"] == commit
    assert payload["tar_commit_id"] == commit
    assert payload["prefix"] == "chirality-library-1.2.3/"
    assert payload["tracked_files"] == 6
    assert payload["archived_files"] == 6
    assert payload["license_present"] is True
    assert payload["findings"] == []


def test_build_enforces_0022_modes_even_under_permissive_0002_umask(tmp_path):
    repo, commit = _init_sample_repo(tmp_path)
    out = tmp_path / "archive.tar.gz"

    # Run inside a child process whose umask is 0002 (group-writable default).
    helper = (
        "import os, sys; "
        "os.umask(0o002); "
        f"sys.path.insert(0, {str(SCRIPT.parent)!r}); "
        "import build_release_archive as m; "
        f"raise SystemExit(m.main(['--repo', {str(repo)!r}, '--rev', {commit!r}, '--output', {str(out)!r}]))"
    )
    proc = subprocess.run([sys.executable, "-c", helper], capture_output=True, text=True)
    assert proc.returncode == 0, proc.stdout + proc.stderr

    result = archive_tool.verify_archive(repo, out, commit)
    assert result.ok, result.findings


def test_check_rejects_group_writable_0664_and_0775_modes_from_umask_0002(tmp_path):
    """Regression test for the pre-3.9.0 group-writable archive defect."""
    repo, commit = _init_sample_repo(tmp_path)
    bad_archive = tmp_path / "group-writable.tar.gz"
    subprocess.run(
        [
            "git", "-C", str(repo),
            "-c", "tar.umask=0002",
            "archive", "--format=tar.gz", "--prefix=chirality-library-bad/",
            "-o", str(bad_archive), commit,
        ],
        check=True,
    )

    result = archive_tool.verify_archive(repo, bad_archive, commit, prefix="chirality-library-bad/")
    assert not result.ok
    joined = "\n".join(result.findings)
    assert "expected 0644 (git 100644), got 0664" in joined
    assert "expected 0755 (git 100755), got 0775" in joined
    assert "Directory mode mismatch" in joined and "got 0775" in joined


def test_check_rejects_missing_embedded_commit_id_and_wrong_commit(tmp_path):
    repo, commit1 = _init_sample_repo(tmp_path)
    (repo / "README.md").write_text("# v2\n", encoding="utf-8")
    _git(repo, "commit", "-am", "Second commit")
    commit2 = _git(repo, "rev-parse", "HEAD")

    archive1 = tmp_path / "c1.tar.gz"
    res1 = archive_tool.build_and_verify_archive(repo, commit1, archive1, prefix="lib/")
    assert res1.ok

    # Verifying commit1's archive against commit2 must fail on commit ID + bytes.
    mismatch = archive_tool.verify_archive(repo, archive1, commit2, prefix="lib/")
    assert not mismatch.ok
    assert any("Embedded tar commit ID mismatch" in f for f in mismatch.findings)
    assert any("Byte mismatch for 'README.md'" in f for f in mismatch.findings)

    # Hand-built tar without git archive's pax_global_header must fail commit ID check.
    forged = tmp_path / "forged.tar.gz"
    with tarfile.open(archive1, "r:gz") as src, tarfile.open(forged, "w:gz") as dst:
        for member in src.getmembers():
            data = src.extractfile(member) if member.isreg() else None
            dst.addfile(member, data)
    forged_res = archive_tool.verify_archive(repo, forged, commit1, prefix="lib/")
    assert not forged_res.ok
    assert any("git get-tar-commit-id failed" in f for f in forged_res.findings)


@pytest.mark.parametrize(
    "case_name,expected_fragment",
    [
        ("extra_file", "Extra file not in Git tree: 'injected.txt'"),
        ("missing_file", "Missing tracked file from archive: 'README.md'"),
        ("mutated_bytes", "Byte mismatch for 'README.md'"),
        ("wrong_exec_mode", "File mode mismatch for 'sub/run.sh': expected 0755 (git 100755), got 0644"),
        ("setuid_bit", "File mode mismatch for 'sub/run.sh': expected 0755 (git 100755), got 4755"),
        ("stray_empty_dir", "Unexpected directory not containing tracked files: 'stray'"),
        ("duplicate_member", "Duplicate tar member path: 'lib/README.md'"),
        ("traversal_path", "Unsafe tar member path segments rejected"),
        ("bad_symlink_target", "Symlink target mismatch for 'LINK.md'"),
        ("hardlink_member", "Unsupported tar member type"),
    ],
)
def test_check_rejects_archive_tampering(tmp_path, case_name, expected_fragment):
    repo, commit = _init_sample_repo(tmp_path)
    good = tmp_path / "good.tar.gz"
    assert archive_tool.build_and_verify_archive(repo, commit, good, prefix="lib/").ok

    tampered = tmp_path / f"{case_name}.tar.gz"

    def mutate(src_tar: tarfile.TarFile, dst_tar: tarfile.TarFile) -> None:
        for member in src_tar.getmembers():
            rel = member.name[len("lib/"):] if member.name.startswith("lib/") else member.name
            if case_name == "missing_file" and rel == "README.md":
                continue
            info = tarfile.TarInfo(name=member.name)
            info.type = member.type
            info.mode = member.mode
            info.size = member.size
            info.mtime = member.mtime
            info.linkname = member.linkname
            payload = src_tar.extractfile(member).read() if member.isreg() else None

            if case_name == "mutated_bytes" and rel == "README.md":
                payload = b"# Tampered\n"
                info.size = len(payload)
            elif case_name == "wrong_exec_mode" and rel == "sub/run.sh":
                info.mode = 0o644
            elif case_name == "setuid_bit" and rel == "sub/run.sh":
                info.mode = 0o4755
            elif case_name == "bad_symlink_target" and rel == "LINK.md":
                info.linkname = "/etc/passwd"

            dst_tar.addfile(info, io.BytesIO(payload) if payload is not None else None)
            if case_name == "duplicate_member" and rel == "README.md":
                dst_tar.addfile(info, io.BytesIO(payload))

        if case_name == "extra_file":
            extra = tarfile.TarInfo(name="lib/injected.txt")
            data = b"extra\n"
            extra.size = len(data)
            extra.mode = 0o644
            dst_tar.addfile(extra, io.BytesIO(data))
        elif case_name == "stray_empty_dir":
            d = tarfile.TarInfo(name="lib/stray")
            d.type = tarfile.DIRTYPE
            d.mode = 0o755
            dst_tar.addfile(d)
        elif case_name == "traversal_path":
            bad = tarfile.TarInfo(name="lib/../escape.txt")
            data = b"nope\n"
            bad.size = len(data)
            bad.mode = 0o644
            dst_tar.addfile(bad, io.BytesIO(data))
        elif case_name == "hardlink_member":
            lnk = tarfile.TarInfo(name="lib/hard.md")
            lnk.type = tarfile.LNKTYPE
            lnk.linkname = "lib/README.md"
            dst_tar.addfile(lnk)

    _rewrite_tar_gz(good, tampered, mutate)
    result = archive_tool.verify_archive(repo, tampered, commit, prefix="lib/")
    assert not result.ok
    assert any(expected_fragment in f for f in result.findings), result.findings


def test_checksum_mismatch_and_overwrite_guard(tmp_path):
    repo, commit = _init_sample_repo(tmp_path)
    out = tmp_path / "lib.tar.gz"
    assert archive_tool.main(["--repo", str(repo), "--rev", commit, "--output", str(out)]) == 0
    original_bytes = out.read_bytes()

    # Refuses overwrite without --force.
    assert archive_tool.main(["--repo", str(repo), "--rev", commit, "--output", str(out)]) == 2
    assert out.read_bytes() == original_bytes

    # Overwrites cleanly with --force.
    assert archive_tool.main(
        ["--repo", str(repo), "--rev", commit, "--output", str(out), "--force"]
    ) == 0

    # Wrong expected SHA-256 fails with exit 1.
    rc = archive_tool.main(
        [
            "--repo", str(repo),
            "--rev", commit,
            "--check", str(out),
            "--expected-sha256", "0" * 64,
        ]
    )
    assert rc == 1
