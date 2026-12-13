---
name: tools-release-guide
description: Release archive builder and verifier and local release checks.
metadata:
  kind: instruction
  surface: tool
---
# Release tools

Run from a Git checkout with Python 3 and Git (no third-party packages are
required). Neither tool creates tags, publishes a GitHub release, or pushes to
a remote; release remains an owner act.

## `build_release_archive.py`

Builds a release `.tar.gz` archive from one exact committed Git revision using
`git -c tar.umask=0022 archive` and verifies it against that revision's tracked
Git objects (`DEL-05-01` AC-003 / VER-003).

Build and verify an archive (writing an optional SHA-256 checksum file):

```sh
python3 tools/release/build_release_archive.py \
  --rev <commit-or-tag> \
  --version <version> \
  --output /path/to/chirality-library-<version>.tar.gz \
  --checksum-output /path/to/chirality-library-<version>.tar.gz.sha256
```

Verify an existing `.tar.gz` or `.tar` archive without modifying it:

```sh
python3 tools/release/build_release_archive.py \
  --check /path/to/chirality-library-<version>.tar.gz \
  --rev <commit-or-tag> \
  --checksum-file /path/to/chirality-library-<version>.tar.gz.sha256
```

Checks enforced:

- Embedded commit ID (`git get-tar-commit-id`) equals the resolved commit SHA.
- Every archived path lies under the expected prefix, with no absolute paths,
  `..` segments, duplicates, missing tracked files, extra files, or stray empty
  directories.
- Every archived regular file matches its Git blob's exact byte length and
  SHA-256 (`git cat-file --batch`) and exact permission mode (`0644` for Git
  `100644`, `0755` for Git `100755`), every directory carries mode `0755`, and
  every symlink matches its Git `120000` target bytes.
- Optional archive SHA-256 verification against `--expected-sha256` or
  `--checksum-file`.

Exit codes: `0` on pass, `1` on verification failure, `2` on invalid usage,
missing Git revision, or refused overwrite (pass `--force` to overwrite).

## `check_release_readiness.py`

Plans or runs provider-neutral local release document and test checks for a
repository root (`python3 tools/release/check_release_readiness.py --repo-root <path>`).
It assesses no dependency conditions and issues no release verdict.
