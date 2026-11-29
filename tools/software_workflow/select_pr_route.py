#!/usr/bin/env python3
"""Classify a change as code/CI (`has_code=true`) or document-only (`has_code=false`).

Used by `.github/workflows/governance-harness.yml` so document-only changes run
safety scans and structural validators without installing lint tools or running
Python lint/compile checks, while any code, script, build/dependency, workflow,
or unrecognized path fails open to the code route.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
from pathlib import Path, PurePosixPath
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[2]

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

    sep = "..." if range_mode == "three-dot" else ".."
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
                f"{base}{sep}{head}",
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


def write_github_output(output_path: str | Path | None, has_code: bool) -> None:
    if not output_path:
        return
    with Path(output_path).open("a", encoding="utf-8") as handle:
        handle.write(f"has_code={'true' if has_code else 'false'}\n")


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

    decision = decide_route(
        base=args.base,
        head=args.head,
        event=args.event,
        range_mode=args.range_mode,
        all_checks=args.all,
        paths=args.paths,
        repo_root=args.repo_root,
    )
    output_path = args.github_output if args.github_output is not None else os.environ.get("GITHUB_OUTPUT")
    write_github_output(output_path, bool(decision["has_code"]))
    print(json.dumps(decision, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
