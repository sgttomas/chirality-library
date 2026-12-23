---
name: tools-release-guide
description: Release archive builder and verifier and local release checks.
metadata:
  kind: instruction
  surface: tool
---
# Release tools

Neither tool creates tags, publishes a GitHub release, or pushes to a remote;
release remains an owner act.

## `build_release_archive.py`

Builds a Chirality Library release `.tar.gz` archive from one exact committed
Git revision using `git --no-replace-objects -c tar.umask=0022 archive` and
verifies it against that revision's full tracked Git tree (`DEL-05-01` AC-003 /
VER-003).

**Dependencies:** Python 3 and Git only (no third-party packages). Any `--repo`
path inside a Git checkout (or default `cwd`) is resolved to the repository's
top-level root so the archive always covers the complete tracked tree.

Build and verify an archive (writing an optional SHA-256 checksum file):

```sh
python3 -B tools/release/build_release_archive.py \
  --rev <commit-or-tag> \
  --version <version> \
  --output /path/to/chirality-library-<version>.tar.gz \
  --checksum-output /path/to/chirality-library-<version>.tar.gz.sha256
```

Verify an existing `.tar.gz` or `.tar` archive without modifying it:

```sh
python3 -B tools/release/build_release_archive.py \
  --check /path/to/chirality-library-<version>.tar.gz \
  --rev <commit-or-tag> \
  --checksum-file /path/to/chirality-library-<version>.tar.gz.sha256
```

Checks enforced:

- Complete gzip stream integrity (deflate stream, CRC32, and trailer).
- Embedded commit ID (`git --no-replace-objects get-tar-commit-id`) equals the
  resolved commit SHA, with Git object replacements disabled throughout.
- Exact tracked-tree path and directory coverage under the expected prefix: no
  absolute paths, `..` segments, duplicates, trailing `/` on non-directory
  members, missing tracked files, extra files, missing required directory
  headers, or stray empty directories, and `LICENSE.md` present.
- Every archived regular file matches its Git blob's exact byte length and
  SHA-256 (`git --no-replace-objects cat-file --batch`) and exact permission
  mode (`0644` for Git `100644`, `0755` for Git `100755`), every directory
  carries mode `0755`, and every symlink matches its Git `120000` target bytes.
- Optional archive SHA-256 verification against `--expected-sha256` or an
  unambiguous UTF-8 `--checksum-file` entry.

Exit codes: `0` on pass, `1` on verification failure, `2` on invalid usage,
missing Git revision, colliding/invalid output paths, or refused overwrite
(pass `--force` to overwrite an existing file or symlink; existing directories
are never overwritten).

## `check_release_readiness.py`

A separate provider-neutral local helper retained for repositories carrying the
six `docs/BUILD_AND_RELEASE.md` through `docs/PROFESSIONAL_BOUNDARY.md`
release documents (not the Chirality Library repository itself). Running its
non-dry-run profiles requires `pytest`, and Rust profiles additionally require
`cargo`. It assesses no dependency conditions and issues no release verdict.
