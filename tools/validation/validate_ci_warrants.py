#!/usr/bin/env python3
"""Verify that GitHub Actions workflow run steps carry # Warrant: or # Setup: annotations.

Every check, validation, lint, routing, or reporting `run:` step in the governed
CI workflows must state in a contiguous `# Warrant: <reason>` YAML comment
directly above that step what standing rule, acceptance criterion, or invariant
it holds.

Pure runner/dependency plumbing steps may use `# Setup: <reason>`, provided the
step's `run:` script does not invoke repository tools, linters, typecheckers,
test runners, non-pip Python invocations, or Git check/diff commands.

Dependencies: Python 3 and PyYAML.
Exit codes: 0 on pass, 1 on warrant findings, 2 on invalid usage or unreadable/malformed YAML.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import json
from pathlib import Path, PurePosixPath
import re
import shlex
import sys
from typing import Any

import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_WORKFLOWS = (
    ".github/workflows/governance-harness.yml",
    ".github/workflows/nightly-full-suite.yml",
    ".github/workflows/report-main-ci-failure.yml",
)

WARRANT_RE = re.compile(r"^#\s*Warrant\s*:(.*)$")
SETUP_RE = re.compile(r"^#\s*Setup\s*:(.*)$")
ENV_ASSIGN_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*=.*$")
PYTHON_EXE_RE = re.compile(r"^python(?:\d+(?:\.\d+)*)?$")
HEREDOC_START_RE = re.compile(r"<<-?\s*(?:'([^']+)'|\"([^\"]+)\"|([A-Za-z0-9_.-]+))")

SHELL_CONTROL_PREFIXES = frozenset({
    "if", "then", "elif", "else", "do", "!", "time", "nohup", "exec",
})
SHELL_WRAPPERS = frozenset({"sh", "bash", "zsh", "dash", "ksh"})
SHELL_SEPARATORS = frozenset({";", "&&", "||", "|", "&", "\n", "(", ")"})

PROHIBITED_SETUP_EXECUTABLES = frozenset({
    "ruff",
    "pytest",
    "py.test",
    "mypy",
    "pyright",
    "basedpyright",
    "flake8",
    "pylint",
    "bandit",
    "shellcheck",
    "shfmt",
    "yamllint",
    "hadolint",
    "eslint",
    "tsc",
    "biome",
    "cargo",
    "rustc",
    "go",
    "golangci-lint",
    "make",
    "just",
    "ctest",
    "tox",
    "nox",
    "pre-commit",
})

PROHIBITED_GIT_SUBCOMMANDS = frozenset({
    "diff",
    "diff-tree",
    "diff-index",
    "status",
    "grep",
    "ls-files",
    "ls-tree",
    "fsck",
    "verify-commit",
    "verify-tag",
    "get-tar-commit-id",
})

ALLOWED_PIP_SUBCOMMANDS = frozenset({"install", "download", "wheel", "cache", "--version", "-V"})
PYTHON_VALUE_FLAGS = frozenset({"-W", "-X", "--check-hash-based-pycs"})
GIT_VALUE_FLAGS = frozenset({"-C", "-c", "--git-dir", "--work-tree", "--namespace", "--super-prefix", "--config-env"})
SUDO_VALUE_FLAGS = frozenset({"-u", "-g", "-p", "-C", "-h", "-r", "-t", "-U"})


class WorkflowFormatError(ValueError):
    """Raised when a workflow file cannot be read or parsed as valid duplicate-free YAML."""


@dataclass
class _Node:
    kind: str  # "mapping" | "sequence" | "scalar"
    value: Any
    start_line: int  # 0-based line where this occurrence begins (alias uses alias line)


def _parse_yaml_tree(text: str, label: str) -> _Node:
    """Parse YAML via event stream, rejecting duplicate keys everywhere and preserving alias positions."""
    try:
        events = list(yaml.parse(text, Loader=yaml.BaseLoader))
    except yaml.YAMLError as exc:
        raise WorkflowFormatError(f"{label}: invalid YAML ({exc})") from exc

    anchors: dict[str, _Node] = {}
    pos = 0

    def parse_node() -> _Node:
        nonlocal pos
        if pos >= len(events):
            raise WorkflowFormatError(f"{label}: unexpected end of YAML stream")
        ev = events[pos]
        pos += 1

        if isinstance(ev, yaml.AliasEvent):
            if ev.anchor not in anchors:
                raise WorkflowFormatError(
                    f"{label}: unresolved YAML alias *{ev.anchor} at line {ev.start_mark.line + 1}"
                )
            target = anchors[ev.anchor]
            # Preserve the alias's own source line so step comments are checked at the alias site.
            return _Node(kind=target.kind, value=target.value, start_line=ev.start_mark.line)

        if isinstance(ev, yaml.ScalarEvent):
            node = _Node(kind="scalar", value=ev.value, start_line=ev.start_mark.line)
            if ev.anchor:
                anchors[ev.anchor] = node
            return node

        if isinstance(ev, yaml.SequenceStartEvent):
            items: list[_Node] = []
            node = _Node(kind="sequence", value=items, start_line=ev.start_mark.line)
            if ev.anchor:
                anchors[ev.anchor] = node
            while pos < len(events) and not isinstance(events[pos], yaml.SequenceEndEvent):
                items.append(parse_node())
            if pos >= len(events):
                raise WorkflowFormatError(f"{label}: unterminated YAML sequence")
            pos += 1  # consume SequenceEndEvent
            return node

        if isinstance(ev, yaml.MappingStartEvent):
            mapping: dict[str, _Node] = {}
            node = _Node(kind="mapping", value=mapping, start_line=ev.start_mark.line)
            if ev.anchor:
                anchors[ev.anchor] = node
            while pos < len(events) and not isinstance(events[pos], yaml.MappingEndEvent):
                key_node = parse_node()
                if key_node.kind != "scalar":
                    raise WorkflowFormatError(
                        f"{label}: non-scalar mapping key at line {key_node.start_line + 1}"
                    )
                key = str(key_node.value)
                if key in mapping:
                    raise WorkflowFormatError(
                        f"{label}: duplicate key {key!r} at line {key_node.start_line + 1}"
                    )
                val_node = parse_node()
                mapping[key] = val_node
            if pos >= len(events):
                raise WorkflowFormatError(f"{label}: unterminated YAML mapping")
            pos += 1  # consume MappingEndEvent
            return node

        raise WorkflowFormatError(
            f"{label}: unexpected YAML event {type(ev).__name__} at line {ev.start_mark.line + 1}"
        )

    # Consume StreamStartEvent and optional DocumentStartEvent.
    if not events or not isinstance(events[pos], yaml.StreamStartEvent):
        raise WorkflowFormatError(f"{label}: empty YAML file")
    pos += 1
    if pos >= len(events) or isinstance(events[pos], yaml.StreamEndEvent):
        raise WorkflowFormatError(f"{label}: empty YAML file")
    if isinstance(events[pos], yaml.DocumentStartEvent):
        pos += 1
    root = parse_node()
    return root


def _occupied_token_lines(text: str, label: str) -> tuple[set[int], set[int]]:
    """Return (lines occupied by YAML content tokens, lines carrying a `-` BlockEntryToken)."""
    occupied: set[int] = set()
    entry_lines: set[int] = set()
    zero_width_tokens = (
        yaml.StreamStartToken,
        yaml.StreamEndToken,
        yaml.BlockMappingStartToken,
        yaml.BlockSequenceStartToken,
        yaml.BlockEndToken,
    )
    try:
        tokens = list(yaml.scan(text, Loader=yaml.BaseLoader))
    except yaml.YAMLError as exc:
        raise WorkflowFormatError(f"{label}: invalid YAML ({exc})") from exc

    for tok in tokens:
        if isinstance(tok, zero_width_tokens):
            continue
        start = tok.start_mark.line
        end = tok.end_mark.line
        if tok.end_mark.column == 0 and end > start:
            end -= 1
        for ln in range(start, end + 1):
            occupied.add(ln)
        if isinstance(tok, yaml.BlockEntryToken):
            entry_lines.add(start)
    return occupied, entry_lines


def _contiguous_preceding_comments(
    lines: list[str],
    step_start_line: int,
    occupied_lines: set[int],
    entry_lines: set[int],
) -> list[str]:
    """Return contiguous standalone YAML `# ...` comment lines immediately above a step."""
    anchor = step_start_line
    # If the step mapping starts on the line after a bare `-` (or `- &anchor`), anchor at `-`.
    if anchor > 0 and (anchor - 1) in entry_lines:
        prev_stripped = lines[anchor - 1].strip()
        if prev_stripped == "-" or prev_stripped.startswith("- &"):
            anchor -= 1

    comments: list[str] = []
    idx = anchor - 1
    while idx >= 0:
        if idx in occupied_lines:
            break
        stripped = lines[idx].strip()
        if not stripped:
            break
        if stripped.startswith("#"):
            comments.append(stripped)
            idx -= 1
            continue
        break
    comments.reverse()
    return comments


def _strip_heredocs(script: str) -> str:
    """Remove heredoc body lines while preserving the command line that opened each heredoc."""
    out: list[str] = []
    active_delims: list[str] = []
    for line in script.splitlines():
        if active_delims:
            if line.strip() == active_delims[0]:
                active_delims.pop(0)
            continue
        out.append(line)
        # Skip full-line comments when looking for heredoc openers.
        if line.lstrip().startswith("#"):
            continue
        for m in HEREDOC_START_RE.finditer(line):
            delim = m.group(1) or m.group(2) or m.group(3)
            if delim:
                active_delims.append(delim)
    return "\n".join(out)


def _extract_command_substitutions(text: str) -> list[str]:
    """Extract inner text of top-level `$(...)` command substitutions outside single quotes."""
    subs: list[str] = []
    i = 0
    n = len(text)
    in_single = False
    while i < n:
        ch = text[i]
        if ch == "\\" and not in_single and i + 1 < n:
            i += 2
            continue
        if ch == "'":
            in_single = not in_single
            i += 1
            continue
        if not in_single and ch == "$" and i + 1 < n and text[i + 1] == "(":
            depth = 1
            j = i + 2
            sub_single = False
            while j < n and depth > 0:
                c = text[j]
                if c == "\\" and not sub_single and j + 1 < n:
                    j += 2
                    continue
                if c == "'":
                    sub_single = not sub_single
                elif not sub_single:
                    if c == "(":
                        depth += 1
                    elif c == ")":
                        depth -= 1
                j += 1
            if depth == 0:
                subs.append(text[i + 2 : j - 1])
                i = j
                continue
        i += 1
    return subs


def _split_shell_commands(script: str) -> list[list[str]]:
    """Tokenize a shell script into simple command word lists, stripping comments."""
    cleaned = _strip_heredocs(script)
    lexer = shlex.shlex(cleaned, posix=True, punctuation_chars=";|&()\n")
    lexer.whitespace = " \t\r"
    lexer.commenters = "#"
    lexer.whitespace_split = False

    commands: list[list[str]] = []
    current: list[str] = []
    for tok in lexer:
        if tok in SHELL_SEPARATORS or (len(tok) > 1 and all(c in ";|&()\n" for c in tok)):
            if current:
                commands.append(current)
                current = []
        else:
            current.append(tok)
    if current:
        commands.append(current)
    return commands


def _strip_redirections(words: list[str]) -> list[str]:
    """Drop shell redirection operators and their targets from a command's words."""
    out: list[str] = []
    skip_next = False
    for w in words:
        if skip_next:
            skip_next = False
            continue
        if re.fullmatch(r"(?:\d*>>?|\d*<<?|&>>?|\d*>&\d*)", w):
            if not re.search(r"&\d+$", w):
                skip_next = True
            continue
        if re.match(r"^(?:\d*>>?|\d*<|&>>?)\S", w):
            continue
        out.append(w)
    return out


def _is_disallowed_python_invocation(args: list[str]) -> str | None:
    """Return a reason if a python invocation is not a pure `pip` package-management command."""
    i = 0
    n = len(args)
    while i < n:
        tok = args[i]
        if tok == "--":
            i += 1
            break
        if tok in ("-V", "--version"):
            return None
        if tok == "-m":
            if i + 1 >= n:
                return "python -m without module"
            module = args[i + 1]
            if module != "pip":
                return f"python -m {module}"
            # Verify the pip subcommand is pure package installation/download.
            j = i + 2
            while j < n and args[j].startswith("-"):
                if args[j] in ("-V", "--version"):
                    return None
                if args[j] in ("--python", "--proxy", "--retries", "--timeout", "--exists-action", "--trusted-host", "--cert", "--client-cert", "--cache-dir", "--log"):
                    j += 2
                else:
                    j += 1
            if j < n and args[j] in ALLOWED_PIP_SUBCOMMANDS:
                return None
            return f"python -m pip {args[j] if j < n else ''}".strip()
        if tok == "-c":
            return "python -c inline script"
        if tok == "-":
            return "python stdin script"
        if tok in PYTHON_VALUE_FLAGS:
            i += 2
            continue
        if tok.startswith(("-W", "-X", "--check-hash-based-pycs=")):
            i += 1
            continue
        if tok.startswith("-") and len(tok) > 1 and not tok.startswith("--"):
            # Combined short flags such as -IB or -Bc or -Im.
            flags = tok[1:]
            for idx_f, ch in enumerate(flags):
                if ch == "c":
                    return "python -c inline script"
                if ch == "m":
                    rest = flags[idx_f + 1 :]
                    module = rest if rest else (args[i + 1] if i + 1 < n else "")
                    if module != "pip":
                        return f"python -m {module}".strip()
                    j = (i + 1) if rest else (i + 2)
                    while j < n and args[j].startswith("-"):
                        j += 1
                    if j < n and args[j] in ALLOWED_PIP_SUBCOMMANDS:
                        return None
                    return f"python -m pip {args[j] if j < n else ''}".strip()
            i += 1
            continue
        if tok.startswith("--"):
            i += 1
            continue
        # Positional script path.
        return f"python script {tok}"
    if i < n:
        return f"python script {args[i]}"
    return "bare python invocation"


def _find_disallowed_setup_command(script: str, depth: int = 0) -> str | None:
    """Return a description if a `# Setup:` shell script invokes a check, tool, or linter."""
    if depth > 4:
        return "excessively nested shell wrapper"
    try:
        commands = _split_shell_commands(script)
    except ValueError as exc:
        return f"unparseable shell script ({exc})"

    # Also inspect any command substitutions `$(...)` outside comments and single quotes.
    for cmd_words in commands:
        for word in cmd_words:
            for sub in _extract_command_substitutions(word):
                hit = _find_disallowed_setup_command(sub, depth=depth + 1)
                if hit:
                    return hit

    for raw_words in commands:
        words = _strip_redirections(raw_words)
        while words and (words[0] in SHELL_CONTROL_PREFIXES or ENV_ASSIGN_RE.match(words[0])):
            words.pop(0)
        if not words:
            continue

        # Unwrap env / sudo / command wrappers.
        while words:
            base = PurePosixPath(words[0]).name.lower()
            if base == "env":
                words.pop(0)
                while words and (words[0].startswith("-") or ENV_ASSIGN_RE.match(words[0])):
                    if words[0] in ("-u", "-C", "-S"):
                        words = words[2:]
                    else:
                        words.pop(0)
                continue
            if base == "sudo":
                words.pop(0)
                while words and words[0].startswith("-"):
                    flag = words.pop(0)
                    if flag in SUDO_VALUE_FLAGS and words:
                        words.pop(0)
                while words and ENV_ASSIGN_RE.match(words[0]):
                    words.pop(0)
                continue
            if base == "command":
                words.pop(0)
                inspect_only = False
                while words and words[0].startswith("-"):
                    flag = words.pop(0)
                    if "v" in flag or "V" in flag:
                        inspect_only = True
                if inspect_only:
                    words = []
                continue
            break

        if not words:
            continue

        exe = words[0]
        base = PurePosixPath(exe).name.lower()
        rest = words[1:]

        # Repo tool or validator script invoked directly.
        if (
            "tools/" in exe
            or base.startswith(("validate_", "check_"))
            or base in ("run_affected_tests.py", "select_pr_route.py", "nightly_ci.py")
        ):
            return f"repository check/tool invocation ({exe})"

        # Python interpreter invocations.
        if PYTHON_EXE_RE.fullmatch(base):
            reason = _is_disallowed_python_invocation(rest)
            if reason is not None:
                return reason
            continue

        # Known linters, typecheckers, test runners, build/check tools.
        if base in PROHIBITED_SETUP_EXECUTABLES:
            return f"check/lint/build tool invocation ({exe})"

        # Git check / diff / verification subcommands.
        if base == "git":
            j = 0
            while j < len(rest) and rest[j].startswith("-"):
                if rest[j] in GIT_VALUE_FLAGS:
                    j += 2
                else:
                    j += 1
            if j < len(rest) and rest[j] in PROHIBITED_GIT_SUBCOMMANDS:
                return f"git {rest[j]}"
            continue

        # Shell wrappers (`bash -c ...`, `sh script.sh`, etc.).
        if base in SHELL_WRAPPERS:
            j = 0
            while j < len(rest):
                tok = rest[j]
                if tok in ("--version", "-V"):
                    break
                if tok == "-c" or (tok.startswith("-") and not tok.startswith("--") and "c" in tok[1:]):
                    if j + 1 < len(rest):
                        hit = _find_disallowed_setup_command(rest[j + 1], depth=depth + 1)
                        if hit:
                            return f"{base} -c ({hit})"
                    break
                if tok.startswith("-"):
                    j += 1
                    continue
                # Executing a shell script file under # Setup:
                return f"shell script invocation ({exe} {tok})"

    return None


def check_workflow_file(path: Path, display_path: str | None = None) -> dict[str, Any]:
    label = display_path or str(path)
    if not path.exists() or not path.is_file():
        raise WorkflowFormatError(f"{label}: workflow file not found")
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        raise WorkflowFormatError(f"{label}: unreadable UTF-8 file ({exc})") from exc

    root = _parse_yaml_tree(text, label)
    occupied_lines, entry_lines = _occupied_token_lines(text, label)

    if root.kind != "mapping":
        raise WorkflowFormatError(f"{label}: expected top-level YAML mapping")
    jobs_node = root.value.get("jobs")
    if jobs_node is None or jobs_node.kind != "mapping" or not jobs_node.value:
        raise WorkflowFormatError(f"{label}: missing or empty top-level 'jobs' mapping")

    lines = text.splitlines()
    findings: list[dict[str, Any]] = []
    run_steps = 0
    warranted = 0
    setup = 0

    for job_id, job_node in jobs_node.value.items():
        if job_node.kind != "mapping":
            raise WorkflowFormatError(f"{label}:jobs.{job_id}: expected YAML mapping")
        steps_node = job_node.value.get("steps")
        if steps_node is None:
            continue
        if steps_node.kind != "sequence":
            raise WorkflowFormatError(f"{label}:jobs.{job_id}.steps: expected YAML sequence")
        for idx, step_node in enumerate(steps_node.value):
            if step_node.kind != "mapping":
                raise WorkflowFormatError(f"{label}:jobs.{job_id}.steps[{idx}]: expected YAML mapping")
            step_map: dict[str, _Node] = step_node.value
            if "run" not in step_map:
                continue
            run_steps += 1
            step_line_0 = step_node.start_line
            step_line = step_line_0 + 1
            name_node = step_map.get("name")
            step_name = (
                str(name_node.value)
                if name_node is not None and name_node.kind == "scalar" and name_node.value
                else f"step[{idx}]"
            )
            run_node = step_map["run"]
            if run_node.kind != "scalar" or not str(run_node.value).strip():
                findings.append({
                    "path": label,
                    "line": step_line,
                    "job": job_id,
                    "step": step_name,
                    "code": "EMPTY_RUN",
                    "detail": "run step has an empty or non-scalar command",
                })
                continue
            run_body = str(run_node.value)
            comments = _contiguous_preceding_comments(lines, step_line_0, occupied_lines, entry_lines)

            warrant_matches = [m.group(1).strip() for c in comments if (m := WARRANT_RE.match(c))]
            setup_matches = [m.group(1).strip() for c in comments if (m := SETUP_RE.match(c))]

            if warrant_matches and setup_matches:
                findings.append({
                    "path": label,
                    "line": step_line,
                    "job": job_id,
                    "step": step_name,
                    "code": "AMBIGUOUS_ANNOTATION",
                    "detail": "step carries both # Warrant: and # Setup:; use only one",
                })
                continue

            if warrant_matches:
                if not any(warrant_matches):
                    findings.append({
                        "path": label,
                        "line": step_line,
                        "job": job_id,
                        "step": step_name,
                        "code": "EMPTY_WARRANT",
                        "detail": "# Warrant: comment must state what rule or criterion the step holds",
                    })
                else:
                    warranted += 1
                continue

            if setup_matches:
                if not any(setup_matches):
                    findings.append({
                        "path": label,
                        "line": step_line,
                        "job": job_id,
                        "step": step_name,
                        "code": "EMPTY_SETUP",
                        "detail": "# Setup: comment must state what runner or dependency plumbing it provides",
                    })
                else:
                    disallowed = _find_disallowed_setup_command(run_body)
                    if disallowed is not None:
                        findings.append({
                            "path": label,
                            "line": step_line,
                            "job": job_id,
                            "step": step_name,
                            "code": "SETUP_ON_CHECK_STEP",
                            "detail": (
                                f"# Setup: is not allowed on a step invoking checks/tools/code "
                                f"({disallowed}); use # Warrant:"
                            ),
                        })
                    else:
                        setup += 1
                continue

            findings.append({
                "path": label,
                "line": step_line,
                "job": job_id,
                "step": step_name,
                "code": "MISSING_WARRANT",
                "detail": "run step lacks a contiguous preceding # Warrant: (or plumbing-only # Setup:) comment",
            })

    if run_steps == 0:
        raise WorkflowFormatError(f"{label}: contains no run steps to inspect")

    return {
        "path": label,
        "run_steps": run_steps,
        "warranted": warranted,
        "setup": setup,
        "findings": findings,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "workflows",
        nargs="*",
        help="Workflow YAML files to inspect (defaults to the three Library CI workflows).",
    )
    parser.add_argument(
        "--repo",
        default=str(REPO_ROOT),
        help="Repository root used when resolving default workflow paths.",
    )
    parser.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON summary.")
    args = parser.parse_args(argv)

    repo_root = Path(args.repo).resolve()
    if args.workflows:
        targets = [(Path(w), w) for w in args.workflows]
    else:
        targets = [(repo_root / rel, rel) for rel in DEFAULT_WORKFLOWS]

    all_findings: list[dict[str, Any]] = []
    file_reports: list[dict[str, Any]] = []
    total_steps = 0
    total_warranted = 0
    total_setup = 0

    try:
        for path, label in targets:
            rep = check_workflow_file(path, display_path=label)
            file_reports.append(rep)
            all_findings.extend(rep["findings"])
            total_steps += rep["run_steps"]
            total_warranted += rep["warranted"]
            total_setup += rep["setup"]
    except WorkflowFormatError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    if args.as_json:
        print(json.dumps({
            "ok": not all_findings,
            "workflows": len(file_reports),
            "run_steps": total_steps,
            "warranted": total_warranted,
            "setup": total_setup,
            "findings": all_findings,
        }, indent=2))
    else:
        for f in all_findings:
            print(f"FAIL: {f['path']}:{f['line']}: {f['job']}/{f['step']} [{f['code']}]: {f['detail']}")
        status = "FAIL" if all_findings else "PASS"
        print(
            f"{status}: {len(file_reports)} workflow(s), {total_steps} run step(s) checked "
            f"({total_warranted} warranted, {total_setup} setup); {len(all_findings)} finding(s)."
        )
    return 1 if all_findings else 0


if __name__ == "__main__":
    raise SystemExit(main())
