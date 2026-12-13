#!/usr/bin/env python3
"""Build and verify exact-mode Git release archives for Chirality Library.

Automates the DEL-05-01 AC-003 / VER-003 archive contract:
- Builds from integrated Git commit objects with `-c tar.umask=0022` so archived
  regular files carry mode 0644, executables carry 0755, and directories carry
  0755 (never group-writable 0664/0775).
- Verifies an archive against its exact committed Git tree: embedded commit ID
  (`git get-tar-commit-id`), exact paths (no missing, extra, duplicate, or
  unsafe paths), exact bytes (SHA-256 and size against `git cat-file --batch`),
  exact file and directory modes, symlink targets, and archive SHA-256.

Requires only Python 3 and Git. Performs no release, tagging, or network action.
"""

from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import os
import re
import subprocess
import sys
import tarfile
import tempfile
from dataclasses import dataclass, field
from pathlib import Path

GZIP_MAGIC = b"\x1f\x8b"
HEX_40_RE = re.compile(r"^[0-9a-f]{40}$")
HEX_64_RE = re.compile(r"^[0-9a-f]{64}$")
SAFE_VERSION_RE = re.compile(r"^[A-Za-z0-9._-]+$")

EXPECTED_FILE_MODES = {
    "100644": 0o644,
    "100755": 0o755,
}
EXPECTED_DIR_MODE = 0o755


@dataclass(frozen=True)
class GitEntry:
    path: str
    git_mode: str
    obj_type: str
    blob_sha: str


@dataclass(frozen=True)
class BlobDigest:
    size: int
    sha256: str
    raw_bytes: bytes | None = None


@dataclass
class VerificationResult:
    ok: bool
    archive: str
    commit: str
    tar_commit_id: str | None
    prefix: str
    sha256: str
    tracked_files: int
    archived_files: int
    archived_dirs: int
    license_present: bool
    findings: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, object]:
        return {
            "ok": self.ok,
            "archive": self.archive,
            "commit": self.commit,
            "tar_commit_id": self.tar_commit_id,
            "prefix": self.prefix,
            "sha256": self.sha256,
            "tracked_files": self.tracked_files,
            "archived_files": self.archived_files,
            "archived_dirs": self.archived_dirs,
            "license_present": self.license_present,
            "findings": self.findings,
        }


class ArchiveToolError(RuntimeError):
    """Raised on invalid invocation, missing Git objects, or I/O errors."""


def _run_git(repo: Path, args: list[str], *, input_bytes: bytes | None = None) -> bytes:
    proc = subprocess.run(
        ["git", "-C", str(repo), *args],
        input=input_bytes,
        capture_output=True,
        check=False,
    )
    if proc.returncode != 0:
        detail = proc.stderr.decode("utf-8", errors="replace").strip()
        raise ArchiveToolError(f"git {' '.join(args)} failed (exit {proc.returncode}): {detail}")
    return proc.stdout


def resolve_commit(repo: Path, rev: str) -> str:
    out = _run_git(repo, ["rev-parse", "--verify", f"{rev}^{{commit}}"])
    commit = out.decode("ascii").strip()
    if not HEX_40_RE.match(commit):
        raise ArchiveToolError(f"Resolved commit for {rev!r} is not a 40-char SHA: {commit!r}")
    return commit


def validate_prefix(prefix: str) -> str:
    if prefix == "":
        return ""
    if "\x00" in prefix or "\\" in prefix:
        raise ArchiveToolError(f"Unsafe prefix (NUL or backslash): {prefix!r}")
    if prefix.startswith("/"):
        raise ArchiveToolError(f"Prefix must be relative, not absolute: {prefix!r}")
    normalized = prefix if prefix.endswith("/") else f"{prefix}/"
    parts = [part for part in normalized.split("/") if part != ""]
    if not parts or any(part in {".", ".."} for part in parts):
        raise ArchiveToolError(f"Unsafe prefix path segments: {prefix!r}")
    return "/".join(parts) + "/"


def default_prefix(commit: str, version: str | None) -> str:
    if version is not None:
        if not SAFE_VERSION_RE.match(version) or version in {".", ".."}:
            raise ArchiveToolError(f"Unsafe --version value: {version!r}")
        return f"chirality-library-{version}/"
    return f"chirality-library-{commit[:12]}/"


def compute_file_sha256(path: Path) -> str:
    hasher = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            hasher.update(chunk)
    return hasher.hexdigest()


def parse_checksum_file(checksum_file: Path, archive_name: str) -> str:
    lines = [
        line.strip()
        for line in checksum_file.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    if not lines:
        raise ArchiveToolError(f"Checksum file is empty: {checksum_file}")
    entries: list[tuple[str, str]] = []
    for line in lines:
        parts = line.split(maxsplit=1)
        if len(parts) != 2 or not HEX_64_RE.match(parts[0].lower()):
            raise ArchiveToolError(f"Malformed checksum line in {checksum_file}: {line!r}")
        digest = parts[0].lower()
        name = parts[1].lstrip("*")
        entries.append((digest, name))
    for digest, name in entries:
        if name == archive_name or Path(name).name == archive_name:
            return digest
    if len(entries) == 1:
        raise ArchiveToolError(
            f"Checksum file {checksum_file} lists {entries[0][1]!r}, not {archive_name!r}"
        )
    raise ArchiveToolError(f"No checksum entry for {archive_name!r} in {checksum_file}")


def read_tar_commit_id(archive_path: Path) -> tuple[str | None, str | None]:
    """Read the commit ID embedded by `git archive` via `git get-tar-commit-id`."""
    with archive_path.open("rb") as raw:
        magic = raw.read(2)
    opener = gzip.open if magic == GZIP_MAGIC else open
    try:
        with opener(archive_path, "rb") as stream:
            header_sample = stream.read(65536)
    except OSError as exc:
        return None, f"Could not decompress archive header: {exc}"

    proc = subprocess.run(
        ["git", "get-tar-commit-id"],
        input=header_sample,
        capture_output=True,
        check=False,
    )
    if proc.returncode != 0:
        detail = proc.stderr.decode("utf-8", errors="replace").strip()
        return None, f"git get-tar-commit-id failed (exit {proc.returncode}): {detail or 'no embedded commit ID'}"
    commit_id = proc.stdout.decode("ascii", errors="replace").strip()
    if not HEX_40_RE.match(commit_id):
        return None, f"git get-tar-commit-id returned invalid commit ID: {commit_id!r}"
    return commit_id, None


def list_tracked_entries(repo: Path, commit: str) -> dict[str, GitEntry]:
    raw = _run_git(repo, ["ls-tree", "-r", "-z", commit])
    entries: dict[str, GitEntry] = {}
    for record in raw.split(b"\x00"):
        if not record:
            continue
        meta, sep, path_bytes = record.partition(b"\t")
        if not sep:
            raise ArchiveToolError(f"Unexpected ls-tree record: {record!r}")
        mode_s, obj_type, blob_sha = meta.decode("ascii").split(" ")
        rel_path = path_bytes.decode("utf-8", errors="surrogateescape")
        entries[rel_path] = GitEntry(
            path=rel_path,
            git_mode=mode_s,
            obj_type=obj_type,
            blob_sha=blob_sha,
        )
    return entries


def read_blob_digests(repo: Path, entries: dict[str, GitEntry]) -> dict[str, BlobDigest]:
    """Hash all tracked blobs in one `git cat-file --batch` pass."""
    unique_blobs: dict[str, bool] = {}
    for entry in entries.values():
        if entry.obj_type != "blob":
            continue
        keep_raw = entry.git_mode == "120000"
        unique_blobs[entry.blob_sha] = unique_blobs.get(entry.blob_sha, False) or keep_raw

    if not unique_blobs:
        return {}

    ordered_shas = sorted(unique_blobs)
    proc = subprocess.Popen(
        ["git", "-C", str(repo), "cat-file", "--batch"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    assert proc.stdin is not None and proc.stdout is not None and proc.stderr is not None

    request = "".join(f"{sha}\n" for sha in ordered_shas).encode("ascii")
    proc.stdin.write(request)
    proc.stdin.close()

    digests: dict[str, BlobDigest] = {}
    for expected_sha in ordered_shas:
        header_line = proc.stdout.readline()
        if not header_line:
            stderr_text = proc.stderr.read().decode("utf-8", errors="replace").strip()
            raise ArchiveToolError(f"Unexpected EOF from git cat-file --batch for {expected_sha}: {stderr_text}")
        parts = header_line.decode("ascii").strip().split(" ")
        if len(parts) != 3 or parts[1] == "missing":
            raise ArchiveToolError(f"Missing Git blob {expected_sha}: {header_line!r}")
        got_sha, obj_type, size_s = parts
        if got_sha != expected_sha or obj_type != "blob":
            raise ArchiveToolError(f"Unexpected cat-file header {header_line!r} for {expected_sha}")
        size = int(size_s)
        remaining = size
        hasher = hashlib.sha256()
        chunks: list[bytes] | None = [] if unique_blobs[expected_sha] else None
        while remaining > 0:
            chunk = proc.stdout.read(min(remaining, 65536))
            if not chunk:
                raise ArchiveToolError(f"Truncated blob stream for {expected_sha}")
            hasher.update(chunk)
            if chunks is not None:
                chunks.append(chunk)
            remaining -= len(chunk)
        newline = proc.stdout.read(1)
        if newline != b"\n":
            raise ArchiveToolError(f"Protocol framing error after blob {expected_sha}")
        raw_bytes = b"".join(chunks) if chunks is not None else None
        digests[expected_sha] = BlobDigest(size=size, sha256=hasher.hexdigest(), raw_bytes=raw_bytes)

    stderr_text = proc.stderr.read().decode("utf-8", errors="replace").strip()
    rc = proc.wait()
    if rc != 0:
        raise ArchiveToolError(f"git cat-file --batch failed (exit {rc}): {stderr_text}")
    return digests


def _validate_member_path(raw_name: str) -> tuple[str | None, str | None]:
    if not raw_name or "\x00" in raw_name or "\\" in raw_name:
        return None, f"Unsafe tar member path: {raw_name!r}"
    if raw_name.startswith("/"):
        return None, f"Absolute tar member path rejected: {raw_name!r}"
    stripped = raw_name.rstrip("/")
    if not stripped:
        return None, f"Empty tar member path rejected: {raw_name!r}"
    parts = stripped.split("/")
    if any(part in {"", ".", ".."} for part in parts):
        return None, f"Unsafe tar member path segments rejected: {raw_name!r}"
    return "/".join(parts), None


def _infer_prefix(member_paths: list[str], tracked_entries: dict[str, GitEntry]) -> str:
    if not member_paths:
        return ""
    first_components = {path.split("/", 1)[0] for path in member_paths}
    if len(first_components) != 1:
        return ""
    candidate = next(iter(first_components))
    tracked_top_levels = {path.split("/", 1)[0] for path in tracked_entries}
    if candidate not in tracked_top_levels:
        return f"{candidate}/"
    return ""


def _allowed_directories(tracked_paths: set[str]) -> set[str]:
    dirs: set[str] = set()
    for rel_path in tracked_paths:
        parts = rel_path.split("/")
        for index in range(1, len(parts)):
            dirs.add("/".join(parts[:index]))
    return dirs


def verify_archive(
    repo: Path,
    archive_path: Path,
    rev: str,
    *,
    prefix: str | None = None,
    expected_sha256: str | None = None,
) -> VerificationResult:
    if not archive_path.is_file():
        raise ArchiveToolError(f"Archive not found: {archive_path}")

    commit = resolve_commit(repo, rev)
    actual_sha256 = compute_file_sha256(archive_path)
    findings: list[str] = []

    if expected_sha256 is not None:
        normalized_expected = expected_sha256.strip().lower()
        if not HEX_64_RE.match(normalized_expected):
            raise ArchiveToolError(f"Invalid --expected-sha256 digest: {expected_sha256!r}")
        if actual_sha256 != normalized_expected:
            findings.append(
                f"Archive SHA-256 mismatch: expected {normalized_expected}, got {actual_sha256}"
            )

    tar_commit_id, commit_id_err = read_tar_commit_id(archive_path)
    if commit_id_err is not None:
        findings.append(commit_id_err)
    elif tar_commit_id != commit:
        findings.append(
            f"Embedded tar commit ID mismatch: expected {commit}, got {tar_commit_id}"
        )

    tracked = list_tracked_entries(repo, commit)
    unsupported_git_entries = [
        entry for entry in tracked.values()
        if entry.obj_type != "blob" or entry.git_mode not in {"100644", "100755", "120000"}
    ]
    for entry in unsupported_git_entries:
        findings.append(
            f"Unsupported tracked Git entry {entry.path!r} ({entry.git_mode} {entry.obj_type})"
        )

    digests = read_blob_digests(repo, tracked)
    allowed_dirs = _allowed_directories(set(tracked))

    explicit_prefix = validate_prefix(prefix) if prefix is not None else None
    resolved_prefix = explicit_prefix if explicit_prefix is not None else ""

    archived_files: set[str] = set()
    archived_dirs: set[str] = set()
    seen_raw_paths: set[str] = set()

    try:
        with tarfile.open(archive_path, mode="r:*") as tar:
            members = tar.getmembers()
            normalized_members: list[tuple[tarfile.TarInfo, str]] = []
            for member in members:
                norm_path, err = _validate_member_path(member.name)
                if err is not None:
                    findings.append(err)
                    continue
                assert norm_path is not None
                if norm_path in seen_raw_paths:
                    findings.append(f"Duplicate tar member path: {norm_path!r}")
                    continue
                seen_raw_paths.add(norm_path)
                normalized_members.append((member, norm_path))

            if explicit_prefix is None:
                resolved_prefix = _infer_prefix(
                    [norm for _, norm in normalized_members],
                    tracked,
                )

            prefix_root = resolved_prefix.rstrip("/")
            for member, norm_path in normalized_members:
                if resolved_prefix:
                    if norm_path == prefix_root:
                        rel_path = ""
                    elif norm_path.startswith(resolved_prefix):
                        rel_path = norm_path[len(resolved_prefix):]
                    else:
                        findings.append(
                            f"Tar member {norm_path!r} lies outside expected prefix {resolved_prefix!r}"
                        )
                        continue
                else:
                    rel_path = norm_path

                perm_bits = member.mode & 0o7777

                if member.isdir():
                    if perm_bits != EXPECTED_DIR_MODE:
                        findings.append(
                            f"Directory mode mismatch for {norm_path!r}: "
                            f"expected {EXPECTED_DIR_MODE:04o}, got {perm_bits:04o}"
                        )
                    if rel_path != "" and rel_path not in allowed_dirs:
                        findings.append(f"Unexpected directory not containing tracked files: {rel_path!r}")
                    archived_dirs.add(rel_path)
                    continue

                if rel_path == "":
                    findings.append(f"Non-directory member occupies prefix root: {norm_path!r}")
                    continue

                if member.isreg():
                    archived_files.add(rel_path)
                    entry = tracked.get(rel_path)
                    if entry is None:
                        findings.append(f"Extra file not in Git tree: {rel_path!r}")
                        continue
                    expected_mode = EXPECTED_FILE_MODES.get(entry.git_mode)
                    if expected_mode is None:
                        findings.append(
                            f"Type mismatch for {rel_path!r}: Git entry is {entry.git_mode}, archive has regular file"
                        )
                        continue
                    if perm_bits != expected_mode:
                        findings.append(
                            f"File mode mismatch for {rel_path!r}: "
                            f"expected {expected_mode:04o} (git {entry.git_mode}), got {perm_bits:04o}"
                        )
                    extracted = tar.extractfile(member)
                    if extracted is None:
                        findings.append(f"Could not read archived file bytes for {rel_path!r}")
                        continue
                    hasher = hashlib.sha256()
                    actual_size = 0
                    for chunk in iter(lambda: extracted.read(65536), b""):
                        hasher.update(chunk)
                        actual_size += len(chunk)
                    expected_blob = digests[entry.blob_sha]
                    if actual_size != expected_blob.size or hasher.hexdigest() != expected_blob.sha256:
                        findings.append(
                            f"Byte mismatch for {rel_path!r}: "
                            f"expected size={expected_blob.size} sha256={expected_blob.sha256}, "
                            f"got size={actual_size} sha256={hasher.hexdigest()}"
                        )
                    continue

                if member.issym():
                    archived_files.add(rel_path)
                    entry = tracked.get(rel_path)
                    if entry is None:
                        findings.append(f"Extra symlink not in Git tree: {rel_path!r}")
                        continue
                    if entry.git_mode != "120000":
                        findings.append(
                            f"Type mismatch for {rel_path!r}: Git entry is {entry.git_mode}, archive has symlink"
                        )
                        continue
                    expected_blob = digests[entry.blob_sha]
                    actual_target = member.linkname.encode("utf-8", errors="surrogateescape")
                    if actual_target != expected_blob.raw_bytes:
                        findings.append(
                            f"Symlink target mismatch for {rel_path!r}: "
                            f"expected {expected_blob.raw_bytes!r}, got {actual_target!r}"
                        )
                    continue

                findings.append(
                    f"Unsupported tar member type for {norm_path!r}: type={member.type!r}"
                )
    except (tarfile.TarError, OSError) as exc:
        findings.append(f"Failed reading archive {archive_path}: {exc}")

    missing = sorted(set(tracked) - archived_files)
    for rel_path in missing:
        findings.append(f"Missing tracked file from archive: {rel_path!r}")

    license_present = "LICENSE.md" in archived_files
    return VerificationResult(
        ok=len(findings) == 0,
        archive=str(archive_path),
        commit=commit,
        tar_commit_id=tar_commit_id,
        prefix=resolved_prefix,
        sha256=actual_sha256,
        tracked_files=len(tracked),
        archived_files=len(archived_files),
        archived_dirs=len(archived_dirs),
        license_present=license_present,
        findings=findings,
    )


def build_and_verify_archive(
    repo: Path,
    rev: str,
    output_path: Path,
    *,
    prefix: str | None = None,
    version: str | None = None,
    checksum_output: Path | None = None,
    force: bool = False,
) -> VerificationResult:
    commit = resolve_commit(repo, rev)
    resolved_prefix = validate_prefix(prefix) if prefix is not None else default_prefix(commit, version)

    if output_path.exists() and not force:
        raise ArchiveToolError(f"Output archive already exists (pass --force to overwrite): {output_path}")
    if checksum_output is not None and checksum_output.exists() and not force:
        raise ArchiveToolError(
            f"Checksum output already exists (pass --force to overwrite): {checksum_output}"
        )

    output_path.parent.mkdir(parents=True, exist_ok=True)
    if checksum_output is not None:
        checksum_output.parent.mkdir(parents=True, exist_ok=True)

    fd, tmp_name = tempfile.mkstemp(
        dir=output_path.parent,
        prefix=f".{output_path.name}.",
        suffix=".tmp",
    )
    os.close(fd)
    tmp_path = Path(tmp_name)

    try:
        _run_git(
            repo,
            [
                "-c",
                "tar.umask=0022",
                "archive",
                "--format=tar.gz",
                f"--prefix={resolved_prefix}",
                "-o",
                str(tmp_path),
                commit,
            ],
        )
        os.chmod(tmp_path, 0o644)
        result = verify_archive(repo, tmp_path, commit, prefix=resolved_prefix)
        if not result.ok:
            result.archive = str(output_path)
            return result
        os.replace(tmp_path, output_path)
        result.archive = str(output_path)
        if checksum_output is not None:
            checksum_fd, checksum_tmp_name = tempfile.mkstemp(
                dir=checksum_output.parent,
                prefix=f".{checksum_output.name}.",
                suffix=".tmp",
            )
            os.close(checksum_fd)
            checksum_tmp = Path(checksum_tmp_name)
            try:
                checksum_tmp.write_text(
                    f"{result.sha256}  {output_path.name}\n",
                    encoding="utf-8",
                )
                os.chmod(checksum_tmp, 0o644)
                os.replace(checksum_tmp, checksum_output)
            finally:
                if checksum_tmp.exists():
                    checksum_tmp.unlink()
        return result
    finally:
        if tmp_path.exists():
            tmp_path.unlink()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Build and verify exact-mode Git release archives against committed Git objects."
    )
    parser.add_argument(
        "--repo",
        type=Path,
        default=Path.cwd(),
        help="Path to the Git repository (default: current working directory).",
    )
    parser.add_argument(
        "--rev",
        required=True,
        help="Git revision (commit SHA, tag, or ref) to archive or verify against.",
    )
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument(
        "--output",
        type=Path,
        help="Build a tar.gz release archive at this path using -c tar.umask=0022 and verify it.",
    )
    mode.add_argument(
        "--check",
        type=Path,
        help="Verify an existing release archive (.tar.gz or .tar) against --rev without modifying it.",
    )
    parser.add_argument(
        "--prefix",
        help="Archive root directory prefix (e.g. chirality-library-3.10.1/).",
    )
    parser.add_argument(
        "--version",
        help="Edition version used to form default prefix chirality-library-<version>/ (build mode only).",
    )
    parser.add_argument(
        "--checksum-output",
        type=Path,
        help="Write '<sha256>  <archive-name>' to this path after build+verify passes.",
    )
    parser.add_argument(
        "--expected-sha256",
        help="Expected 64-character SHA-256 hex digest (check mode only).",
    )
    parser.add_argument(
        "--checksum-file",
        type=Path,
        help="Checksum file containing '<sha256>  <archive-name>' to verify against (check mode only).",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Allow overwriting an existing --output or --checksum-output file.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Emit machine-readable JSON summary.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.check is not None:
        if args.version is not None or args.checksum_output is not None or args.force:
            parser.error("--version, --checksum-output, and --force apply only with --output")
        if args.expected_sha256 is not None and args.checksum_file is not None:
            parser.error("Use at most one of --expected-sha256 and --checksum-file")
    else:
        if args.expected_sha256 is not None or args.checksum_file is not None:
            parser.error("--expected-sha256 and --checksum-file apply only with --check")
        if args.prefix is not None and args.version is not None:
            parser.error("Use at most one of --prefix and --version")

    try:
        repo = args.repo.resolve()
        if args.check is not None:
            expected_sha = args.expected_sha256
            if args.checksum_file is not None:
                expected_sha = parse_checksum_file(args.checksum_file, args.check.name)
            result = verify_archive(
                repo,
                args.check,
                args.rev,
                prefix=args.prefix,
                expected_sha256=expected_sha,
            )
        else:
            result = build_and_verify_archive(
                repo,
                args.rev,
                args.output,
                prefix=args.prefix,
                version=args.version,
                checksum_output=args.checksum_output,
                force=args.force,
            )
    except ArchiveToolError as exc:
        if args.json:
            print(json.dumps({"ok": False, "error": str(exc)}, indent=2))
        else:
            print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result.to_dict(), indent=2))
    else:
        status = "PASS" if result.ok else "FAIL"
        print(
            f"{status}: {result.archive} "
            f"(commit={result.commit}, files={result.archived_files}/{result.tracked_files}, "
            f"dirs={result.archived_dirs}, sha256={result.sha256})"
        )
        for finding in result.findings:
            print(f"  - {finding}", file=sys.stderr)

    return 0 if result.ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
