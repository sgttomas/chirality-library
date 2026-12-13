#!/usr/bin/env python3
"""Verify that GitHub Actions workflow run steps carry # Warrant: or # Setup: annotations.

Every check, validation, lint, routing, or reporting `run:` step in the governed
CI workflows must state in a contiguous `# Warrant: <reason>` comment directly
above the step what standing rule, acceptance criterion, or invariant it holds.

Pure runner/dependency plumbing steps may use `# Setup: <reason>`, provided the
step's `run:` script does not invoke repository checks, tools, linters, or tests.

Dependencies: Python 3 and PyYAML.
Exit codes: 0 on pass, 1 on warrant findings, 2 on invalid usage or unreadable/malformed YAML.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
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

# Guard against disguising an actual check/tool/linter/inline-gate step as `# Setup:`.
CHECK_INVOCATION_RE = re.compile(
    r"(?i)(?:\btools/|\btools\.|\bruff\b|\bpytest\b|\bcompileall\b|"
    r"\bvalidate_[a-z0-9_]+|\bcheck_[a-z0-9_]+|\brun_affected_tests\b|"
    r"\bselect_pr_route\b|\bnightly_ci\b|\bpython3?\s+(?:-c\b|-m\s+unittest\b|-(?:\s|$)))"
)


class WorkflowFormatError(ValueError):
    """Raised when a workflow file cannot be read or parsed as a valid mapping."""


def _mapping_items(node: yaml.Node, context: str) -> dict[str, yaml.Node]:
    if not isinstance(node, yaml.MappingNode):
        raise WorkflowFormatError(f"{context}: expected YAML mapping")
    result: dict[str, yaml.Node] = {}
    for key_node, val_node in node.value:
        if not isinstance(key_node, yaml.ScalarNode):
            raise WorkflowFormatError(f"{context}: non-scalar mapping key at line {key_node.start_mark.line + 1}")
        key = str(key_node.value)
        if key in result:
            raise WorkflowFormatError(
                f"{context}: duplicate key {key!r} at line {key_node.start_mark.line + 1}"
            )
        result[key] = val_node
    return result


def _contiguous_preceding_comments(lines: list[str], step_start_line: int) -> list[str]:
    """Return contiguous `# ...` comment lines immediately above the step item."""
    anchor = step_start_line
    # Handle YAML sequence items where `-` sits alone on the preceding line.
    if anchor > 0 and lines[anchor - 1].strip() == "-":
        anchor -= 1
    comments: list[str] = []
    idx = anchor - 1
    while idx >= 0:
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


def check_workflow_file(path: Path, display_path: str | None = None) -> dict[str, Any]:
    label = display_path or str(path)
    if not path.exists() or not path.is_file():
        raise WorkflowFormatError(f"{label}: workflow file not found")
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        raise WorkflowFormatError(f"{label}: unreadable UTF-8 file ({exc})") from exc

    try:
        root = yaml.compose(text, Loader=yaml.BaseLoader)
    except yaml.YAMLError as exc:
        raise WorkflowFormatError(f"{label}: invalid YAML ({exc})") from exc
    if root is None:
        raise WorkflowFormatError(f"{label}: empty YAML file")

    top = _mapping_items(root, label)
    jobs_node = top.get("jobs")
    if jobs_node is None:
        raise WorkflowFormatError(f"{label}: missing top-level 'jobs' mapping")
    jobs = _mapping_items(jobs_node, f"{label}:jobs")
    if not jobs:
        raise WorkflowFormatError(f"{label}: 'jobs' mapping is empty")

    lines = text.splitlines()
    findings: list[dict[str, Any]] = []
    run_steps = 0
    warranted = 0
    setup = 0

    for job_id, job_node in jobs.items():
        job_map = _mapping_items(job_node, f"{label}:jobs.{job_id}")
        steps_node = job_map.get("steps")
        if steps_node is None:
            continue
        if not isinstance(steps_node, yaml.SequenceNode):
            raise WorkflowFormatError(f"{label}:jobs.{job_id}.steps: expected YAML sequence")
        for idx, step_node in enumerate(steps_node.value):
            step_map = _mapping_items(step_node, f"{label}:jobs.{job_id}.steps[{idx}]")
            if "run" not in step_map:
                continue
            run_steps += 1
            step_line_0 = step_node.start_mark.line
            step_line = step_line_0 + 1
            name_node = step_map.get("name")
            step_name = (
                name_node.value
                if isinstance(name_node, yaml.ScalarNode) and name_node.value
                else f"step[{idx}]"
            )
            run_node = step_map["run"]
            if not isinstance(run_node, yaml.ScalarNode) or not str(run_node.value).strip():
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
            comments = _contiguous_preceding_comments(lines, step_line_0)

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
                elif CHECK_INVOCATION_RE.search(run_body):
                    findings.append({
                        "path": label,
                        "line": step_line,
                        "job": job_id,
                        "step": step_name,
                        "code": "SETUP_ON_CHECK_STEP",
                        "detail": "# Setup: is not allowed on a step invoking repository tools, linters, or checks; use # Warrant:",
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
