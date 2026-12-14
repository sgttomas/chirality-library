#!/usr/bin/env python3
"""Resolve scan base ref and classify a change as code/CI (`has_code=true`) or document-only (`has_code=false`).

Used by `.github/workflows/governance-harness.yml` so document-only changes run
safety scans and structural validators without installing lint tools or running
Python lint/compile checks, while any code, script, build/dependency, workflow,
or unrecognized path fails open to the code route.

Scan base resolution (`resolve_scan_base`):
- Initial push (all-zero base SHA): uses Git's empty tree so the full resulting
  tree at `HEAD` is scanned against the empty tree.
- Non-zero PR/push base: verifies locally, attempting a single-commit fetch from
  `origin` if absent, and fails closed (`ScanBaseError`) if recovery fails so
  safety scans never silently fall back to `HEAD^` and miss earlier changes in a
  multi-commit push.
- `workflow_dispatch`: uses `HEAD^` when present, otherwise the empty tree.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path, PurePosixPath
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[2]
EMPTY_TREE_SHA = "4b825dc642cb6eb9a060e54bf8d69288fbee4904"


class ScanBaseError(RuntimeError):
    """Raised when a required PR or push scan base cannot be resolved."""


CODE_EXACT_PATHS: frozenset[str] = frozenset({
    "pyproject.toml",
    "docs/alignment-manual/requirements.txt",
})

CODE_BASENAMES: frozenset[str] = frozenset({
    "cargo.toml",
    "cmakelists.txt",
    "dockerfile",
    "gnumakefile",
    "justfile",
    "makefile",
    "package.json",
    "pyproject.toml",
    "pytest.ini",
    "requirements.txt",
    "setup.cfg",
    "setup.py",
    "tox.ini",
})

CODE_SUFFIXES: frozenset[str] = frozenset({
    ".bash",
    ".bat",
    ".c",
    ".cc",
    ".cfg",
    ".cjs",
    ".cmd",
    ".cpp",
    ".fish",
    ".go",
    ".h",
    ".hpp",
    ".ini",
    ".java",
    ".js",
    ".jsx",
    ".kt",
    ".lock",
    ".mjs",
    ".pl",
    ".ps1",
    ".py",
    ".pyi",
    ".pyw",
    ".rb",
    ".rs",
    ".sh",
    ".swift",
    ".toml",
    ".ts",
    ".tsx",
    ".zsh",
})

DOC_EXACT_PATHS: frozenset[str] = frozenset({
    "AGENTS.md",
    "CLAUDE.md",
    "LICENSE.md",
    "README.md",
    "init-prompt.md",
})

DOC_PREFIXES: tuple[str, ...] = (
    "docs/",
    "workflows/",
    "preserved/workflows/",
    "agents/",
    "execution/",
    ".agents/",
)

DOC_SUFFIXES: frozenset[str] = frozenset({
    ".css",
    ".csv",
    ".gif",
    ".htm",
    ".html",
    ".jpeg",
    ".jpg",
    ".json",
    ".md",
    ".patch",
    ".pdf",
    ".png",
    ".svg",
    ".tsv",
    ".txt",
    ".webp",
    ".yaml",
    ".yml",
})


def _normalize_path(raw: str) -> str:
    cleaned = raw.strip().replace("\\", "/")
    while cleaned.startswith("./"):
        cleaned = cleaned[2:]
    return cleaned


def _is_tools_readme_doc(posix: PurePosixPath) -> bool:
    parts = posix.parts
    return len(parts) == 3 and parts[0] == "tools" and bool(parts[1]) and parts[2] == "README.md"


def _is_zero_sha(ref: str) -> bool:
    stripped = ref.strip()
    return len(stripped) >= 7 and set(stripped) == {"0"}


def _git_verify_commit(ref: str, *, repo_root: Path) -> bool:
    result = subprocess.run(
        ["git", "-C", str(repo_root), "rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}"],
        capture_output=True,
        text=True,
    )
    return result.returncode == 0


def _git_fetch_commit(ref: str, *, repo_root: Path, remote: str = "origin") -> bool:
    result = subprocess.run(
        ["git", "-C", str(repo_root), "fetch", "--no-tags", "--depth=1", remote, ref],
        capture_output=True,
        text=True,
    )
    return result.returncode == 0 and _git_verify_commit(ref, repo_root=repo_root)


def resolve_scan_base(
    *,
    event: str | None,
    base: str | None,
    head: str = "HEAD",
    repo_root: Path = REPO_ROOT,
    allow_fetch: bool = True,
) -> str:
    """Resolve the exact base tree/commit for safety scans.

    - `workflow_dispatch`: returns `<head>^` if present, else `EMPTY_TREE_SHA`.
    - `push` with an all-zero base SHA (initial push): returns `EMPTY_TREE_SHA`
      so the full resulting tree at `HEAD` is scanned against the empty tree.
    - `pull_request` or non-zero `push`: requires a valid commit SHA/ref; tries
      a targeted fetch from `origin` when missing locally, and raises
      `ScanBaseError` if still unavailable (never silently falls back to `HEAD^`).
    """
    if event == "workflow_dispatch":
        parent = f"{head}^"
        if _git_verify_commit(parent, repo_root=repo_root):
            return parent
        return EMPTY_TREE_SHA

    candidate = (base or "").strip()
    if event == "push" and _is_zero_sha(candidate):
        return EMPTY_TREE_SHA

    if not candidate or _is_zero_sha(candidate):
        raise ScanBaseError(
            f"cannot resolve safety-scan base for event={event!r}: missing or zero base {base!r}"
        )

    if _git_verify_commit(candidate, repo_root=repo_root):
        return candidate

    if allow_fetch and _git_fetch_commit(candidate, repo_root=repo_root):
        return candidate

    raise ScanBaseError(
        f"cannot resolve safety-scan base {candidate!r} for event={event!r} "
        "(missing locally and unavailable from origin)"
    )


def classify_path(raw_path: str) -> tuple[bool, str]:
    """Return `(is_code, category_reason)` for a single repository-relative path."""
    path = _normalize_path(raw_path)
    if not path or path.startswith("/") or ".." in PurePosixPath(path).parts:
        return True, "unrecognized-path"

    posix = PurePosixPath(path)
    name_lower = posix.name.lower()
    suffix_lower = posix.suffix.lower()

    if path in CODE_EXACT_PATHS:
        return True, "code-exact-file"
    if name_lower in CODE_BASENAMES:
        return True, "code-build-file"
    if path.startswith(".github/"):
        return True, "ci-workflow-path"
    if path.startswith("tools/"):
        if _is_tools_readme_doc(posix):
            return False, "tools-readme-doc"
        return True, "tools-path"
    if suffix_lower in CODE_SUFFIXES:
        return True, "code-suffix"

    if path in DOC_EXACT_PATHS:
        return False, "doc-exact-file"
    if path.startswith(DOC_PREFIXES) and suffix_lower in DOC_SUFFIXES:
        return False, "doc-directory-file"

    return True, "unclassified-path"


def classify_paths(paths: list[str]) -> dict[str, Any]:
    """Classify a complete list of changed paths."""
    code_paths: list[str] = []
    reasons: set[str] = set()
    for path in paths:
        is_code, reason = classify_path(path)
        if is_code:
            code_paths.append(path)
            reasons.add(reason)

    if not paths:
        return {
            "paths": [],
            "code_paths": [],
            "has_code": False,
            "reason": "no-changed-paths",
        }

    if code_paths:
        return {
            "paths": list(paths),
            "code_paths": code_paths,
            "has_code": True,
            "reason": ",".join(sorted(reasons)),
        }

    return {
        "paths": list(paths),
        "code_paths": [],
        "has_code": False,
        "reason": "document-only",
    }


def git_changed_paths(
    base: str,
    head: str,
    *,
    range_mode: str = "three-dot",
    repo_root: Path = REPO_ROOT,
) -> list[str] | None:
    """Return changed paths between base and head, or None if diff cannot be read."""
    if not base or _is_zero_sha(base):
        return None
    if range_mode not in ("three-dot", "two-dot"):
        raise ValueError(f"unsupported range_mode: {range_mode!r}")

    diff_spec = [base, head] if base == EMPTY_TREE_SHA else [f"{base}{'...' if range_mode == 'three-dot' else '..'}{head}"]
    try:
        output = subprocess.run(
            [
                "git",
                "-C",
                str(repo_root),
                "diff",
                "--name-only",
                "--no-renames",
                "-z",
                *diff_spec,
                "--",
            ],
            capture_output=True,
            text=True,
            check=True,
        ).stdout
    except (OSError, subprocess.CalledProcessError):
        return None
    return sorted(set(filter(None, output.split("\0"))))


def decide_route(
    *,
    base: str | None = None,
    head: str = "HEAD",
    event: str | None = None,
    range_mode: str | None = None,
    all_checks: bool = False,
    paths: list[str] | None = None,
    repo_root: Path = REPO_ROOT,
) -> dict[str, Any]:
    """Compute the PR/push route decision, failing open on unavailable diff inputs."""
    if all_checks:
        return {
            "paths": ["--all"],
            "code_paths": ["--all"],
            "has_code": True,
            "reason": "forced-all",
        }
    if event == "workflow_dispatch":
        return {
            "paths": [],
            "code_paths": [],
            "has_code": True,
            "reason": "workflow-dispatch",
        }
    if paths is not None:
        return classify_paths(paths)

    if not base or _is_zero_sha(base):
        return {
            "paths": [],
            "code_paths": [],
            "has_code": True,
            "reason": "missing-or-zero-base",
        }

    effective_range_mode = range_mode or ("two-dot" if event == "push" else "three-dot")
    diff_paths = git_changed_paths(
        base,
        head,
        range_mode=effective_range_mode,
        repo_root=repo_root,
    )
    if diff_paths is None:
        return {
            "paths": [],
            "code_paths": [],
            "has_code": True,
            "reason": "diff-unavailable",
        }
    return classify_paths(diff_paths)


def write_github_output(output_path: str | Path | None, values: dict[str, str]) -> None:
    if not output_path:
        return
    with Path(output_path).open("a", encoding="utf-8") as handle:
        for key, value in values.items():
            handle.write(f"{key}={value}\n")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--base", default=None, help="base commit or ref for git diff")
    parser.add_argument("--head", default="HEAD", help="head commit or ref (default: HEAD)")
    parser.add_argument(
        "--event",
        choices=("pull_request", "push", "workflow_dispatch"),
        default=None,
        help="GitHub Actions event name (selects two-dot diff for push, forces code route for workflow_dispatch)",
    )
    parser.add_argument(
        "--range-mode",
        choices=("three-dot", "two-dot"),
        default=None,
        help="explicit git diff range mode (overrides --event default)",
    )
    parser.add_argument("--all", action="store_true", help="force has_code=true")
    parser.add_argument(
        "--resolve-base",
        action="store_true",
        help="resolve and emit `base_ref` for safety scans, failing closed if a PR/push base cannot be resolved",
    )
    parser.add_argument(
        "--no-fetch",
        action="store_true",
        help="do not attempt `git fetch origin <base>` when resolving scan base",
    )
    parser.add_argument(
        "--paths",
        nargs="*",
        default=None,
        help="explicit list of changed paths (overrides git diff)",
    )
    parser.add_argument(
        "--repo-root",
        type=Path,
        default=REPO_ROOT,
        help="repository root for git diff",
    )
    parser.add_argument(
        "--github-output",
        default=None,
        help="output file path (defaults to GITHUB_OUTPUT env var)",
    )
    args = parser.parse_args(argv)

    outputs: dict[str, str] = {}
    resolved_base: str | None = None
    if args.resolve_base:
        try:
            resolved_base = resolve_scan_base(
                event=args.event,
                base=args.base,
                head=args.head,
                repo_root=args.repo_root,
                allow_fetch=not args.no_fetch,
            )
        except ScanBaseError as exc:
            print(f"ERROR: {exc}", file=sys.stderr)
            return 1
        outputs["base_ref"] = resolved_base

    route_base = resolved_base if (resolved_base and resolved_base != EMPTY_TREE_SHA) else args.base
    decision = decide_route(
        base=route_base,
        head=args.head,
        event=args.event,
        range_mode=args.range_mode,
        all_checks=args.all,
        paths=args.paths,
        repo_root=args.repo_root,
    )
    if resolved_base is not None:
        decision = {**decision, "base_ref": resolved_base}

    outputs["has_code"] = "true" if decision["has_code"] else "false"
    output_path = args.github_output if args.github_output is not None else os.environ.get("GITHUB_OUTPUT")
    write_github_output(output_path, outputs)
    print(json.dumps(decision, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
