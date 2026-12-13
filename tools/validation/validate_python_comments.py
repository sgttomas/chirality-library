#!/usr/bin/env python3
"""Scan Python `#` comments in changed or specified files for prohibited markers and PR graffiti.

Uses Python's `tokenize` module (`tokenize.COMMENT` tokens only) and validates
Python syntax via `ast.parse` so string literals and docstrings are never
falsely flagged while syntactically invalid Python fails closed. Enforces two
comment-hygiene rules:

1. No bare deferral or workaround markers: `TODO`, `FIXME`, `HACK`, `XXX`,
   `WORKAROUND`, `DEPRECATED` (case-insensitive whole words).
2. No pull-request or review-round narration: `PR #<n>`, `pull request #<n>` /
   `pull request <n>`, `review round`, or `round <n>` (case-insensitive).

Chirality domain identifiers (`DEL-xx-yy`, `SOW-nnn`, etc.) remain allowed in
Python comments because the Library's validators document and test that syntax.

Dependencies: Python 3 and Git (when using `--base`).
Exit codes: 0 on pass, 1 on hygiene findings or unparseable Python, 2 on invalid usage or unreadable inputs.
"""
from __future__ import annotations

import argparse
import ast
import io
import json
import re
import subprocess
import sys
import tokenize
from pathlib import Path
from typing import Any

PYTHON_SUFFIXES = (".py", ".pyi")

RULES: tuple[tuple[str, re.Pattern[str]], ...] = (
    (
        "deferral-marker",
        re.compile(r"\b(?:TODO|FIXME|HACK|XXX|WORKAROUND|DEPRECATED)\b", re.IGNORECASE),
    ),
    (
        "workflow-graffiti",
        re.compile(
            r"\b(?:PR\s*#\d+|pull\s+request\s*#?\d+|review\s+round(?:\s*\d+)?|round\s+\d+)\b",
            re.IGNORECASE,
        ),
    ),
)


class InputError(RuntimeError):
    """Raised when Git references or explicit file paths cannot be read."""


def _git(repo: Path, *args: str) -> bytes:
    if not repo.exists() or not repo.is_dir():
        raise InputError(f"{repo}: repository directory not found")
    try:
        proc = subprocess.run(
            ["git", "--no-replace-objects", *args],
            cwd=repo,
            capture_output=True,
        )
    except OSError as exc:
        raise InputError(f"{repo}: {exc}") from exc
    if proc.returncode != 0:
        err = proc.stderr.decode("utf-8", errors="replace").strip()
        raise InputError(err or f"git {' '.join(args)} failed with exit {proc.returncode}")
    return proc.stdout


def changed_python_files(repo: Path, base: str, head: str) -> list[str]:
    """Return regular added, modified, or retyped `.py`/`.pyi` paths between base and head."""
    raw = _git(
        repo,
        "diff",
        "--raw",
        "--no-renames",
        "--diff-filter=AMT",
        "-z",
        base,
        head,
        "--",
    ).decode("utf-8", errors="surrogateescape")
    if not raw:
        return []
    fields = raw.split("\0")
    paths: list[str] = []
    for meta, path in zip(fields[0::2], fields[1::2]):
        if not meta or not path:
            continue
        parts = meta.split()
        if len(parts) < 2:
            continue
        head_mode = parts[1]
        if head_mode.startswith("100") and path.lower().endswith(PYTHON_SUFFIXES):
            paths.append(path)
    return paths


def scan_python_bytes(path: str, data: bytes) -> list[dict[str, Any]]:
    """Validate Python syntax and inspect `tokenize.COMMENT` tokens in raw file bytes."""
    findings: list[dict[str, Any]] = []
    try:
        ast.parse(data, filename=path)
        tokens = list(tokenize.tokenize(io.BytesIO(data).readline))
    except (tokenize.TokenError, IndentationError, SyntaxError, ValueError, UnicodeDecodeError) as exc:
        line = getattr(exc, "lineno", None) or 1
        return [{
            "path": path,
            "line": line,
            "rule": "unparseable-python",
            "match": type(exc).__name__,
            "comment": str(exc),
        }]

    for tok in tokens:
        if tok.type != tokenize.COMMENT:
            continue
        comment = tok.string
        line = tok.start[0]
        for rule_name, pattern in RULES:
            match = pattern.search(comment)
            if match:
                findings.append({
                    "path": path,
                    "line": line,
                    "rule": rule_name,
                    "match": match.group(0),
                    "comment": comment,
                })
    return findings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--base", help="Git base revision or tree (empty tree scans the full head tree).")
    mode.add_argument("--paths", nargs="+", help="Explicit Python file paths to scan from disk.")
    parser.add_argument("--head", default="HEAD", help="Git head revision (used with --base; default HEAD).")
    parser.add_argument("--repo", default=".", help="Git repository root (used with --base; default cwd).")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")
    args = parser.parse_args(argv)

    all_findings: list[dict[str, Any]] = []
    scanned = 0

    try:
        if args.base is not None:
            repo = Path(
                _git(Path(args.repo).resolve(), "rev-parse", "--show-toplevel").decode("utf-8").strip()
            ).resolve()
            # Resolve both endpoints explicitly so a bad head never looks like an empty diff.
            _git(repo, "rev-parse", "--verify", "--end-of-options", args.base)
            _git(repo, "rev-parse", "--verify", "--end-of-options", args.head)
            paths = changed_python_files(repo, args.base, args.head)
            for rel in paths:
                data = _git(repo, "show", f"{args.head}:{rel}")
                scanned += 1
                all_findings.extend(scan_python_bytes(rel, data))
        else:
            for raw_path in args.paths:
                p = Path(raw_path)
                if not p.exists() or not p.is_file():
                    raise InputError(f"{raw_path}: file not found")
                try:
                    data = p.read_bytes()
                except OSError as exc:
                    raise InputError(f"{raw_path}: {exc}") from exc
                scanned += 1
                all_findings.extend(scan_python_bytes(raw_path, data))
    except InputError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    if args.as_json:
        print(json.dumps({
            "ok": not all_findings,
            "files_scanned": scanned,
            "findings": all_findings,
        }, indent=2))
    else:
        for f in all_findings:
            print(f"BLOCK: {f['path']}:{f['line']}: {f['rule']} ({f['match']}): {f['comment']}")
        status = "BLOCK" if all_findings else "PASS"
        print(f"{status}: {scanned} Python file(s) scanned; {len(all_findings)} comment-hygiene finding(s).")
    return 1 if all_findings else 0


if __name__ == "__main__":
    raise SystemExit(main())
