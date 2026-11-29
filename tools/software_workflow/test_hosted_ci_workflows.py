"""Contracts for hosted GitHub Actions workflows (narrow PR/main harness and nightly full suite)."""
from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]


def workflow(name: str) -> dict:
    return yaml.load((ROOT / ".github/workflows" / name).read_text(encoding="utf-8"), Loader=yaml.BaseLoader)


def step_by_name(steps: list[dict], name: str) -> dict:
    return next(s for s in steps if s.get("name") == name)


def test_governance_harness_triggers_permissions_and_concurrency():
    root = workflow("governance-harness.yml")
    triggers = root["on"]
    assert "pull_request" in triggers
    assert not triggers["pull_request"]
    assert triggers["push"] == {"branches": ["main"]}
    assert "workflow_dispatch" in triggers
    assert "schedule" not in triggers

    assert root["permissions"] == {"contents": "read"}
    assert root["concurrency"]["group"] == "governance-harness-${{ github.event.pull_request.number || github.ref }}"
    assert root["concurrency"]["cancel-in-progress"] == "${{ github.event_name == 'pull_request' }}"


def test_governance_harness_single_required_aggregate():
    jobs = workflow("governance-harness.yml")["jobs"]
    assert jobs["harness"]["name"] == "harness"
    assert jobs["harness"]["if"] == "always()"
    assert set(jobs["harness"]["needs"]) == {"repository-checks"}
    assert "piping" not in jobs and "app-v4" not in jobs


def test_single_required_result_fails_for_any_unsuccessful_child():
    step = workflow("governance-harness.yml")["jobs"]["harness"]["steps"][0]
    for state in ["success", "failure", "cancelled", "skipped"]:
        results = {"repository-checks": {"result": state}}
        process = subprocess.run(
            ["bash", "-c", step["run"]],
            env={**os.environ, "RESULTS": json.dumps(results)},
            capture_output=True,
        )
        assert (process.returncode == 0) == (state == "success")


def test_governance_harness_is_narrow_and_excludes_product_tests():
    job = workflow("governance-harness.yml")["jobs"]["repository-checks"]
    steps = job["steps"]
    all_runs = "\n".join(s.get("run", "") for s in steps)

    # No product test suites or heavy runtime dependencies in the narrow harness.
    for forbidden in (
        "pytest",
        "run_affected_tests.py",
        "zsh",
        ".[ci]",
        ".[all]",
        ".[pdf]",
        "requirements.txt",
    ):
        assert forbidden not in all_runs, f"unexpected {forbidden!r} in narrow governance-harness.yml"

    route_step = step_by_name(steps, "Resolve base ref and select route")
    assert route_step["id"] == "route"
    assert "select_pr_route.py" in route_step["run"]
    assert "if" not in route_step

    # Unconditional safety scans and fast structural validators.
    for name, expected_cmd in [
        ("Declarative execution boundary", "python3 tools/validation/check_execution_boundary.py"),
        ("Unresolved conflict markers", "validate_conflict_markers.py"),
        ("Credential and escaping-link scan", "validate_run_record_leaks.py"),
        ("Consumed role and workflow package contracts", "validate_agent_instructions.py"),
        ("Consumed role and workflow package contracts", "validate_workflow_metadata.py"),
        ("Deliverable dependency structure", "python3 -m tools.deliverables --project . check"),
    ]:
        step = step_by_name(steps, name)
        assert "if" not in step, f"{name} must run unconditionally"
        assert expected_cmd in step["run"]

    # Minimal dependency install split by code vs document route.
    code_deps = step_by_name(steps, "Install code-route dependencies")
    assert code_deps["if"] == "steps.route.outputs.has_code == 'true'"
    assert '".[lint]"' in code_deps["run"]

    doc_deps = step_by_name(steps, "Install document-route dependencies")
    assert doc_deps["if"] == "steps.route.outputs.has_code != 'true'"
    assert doc_deps["run"].strip() == "python3 -m pip install --quiet ."

    # Code-only static checks.
    lint_step = step_by_name(steps, "Python lint (pyflakes rules)")
    assert lint_step["if"] == "steps.route.outputs.has_code == 'true'"
    assert "ruff check ." in lint_step["run"]

    compile_step = step_by_name(steps, "Python syntax compile check")
    assert compile_step["if"] == "steps.route.outputs.has_code == 'true'"
    assert "python3 -m compileall -q tools docs/alignment-manual/render_manual.py" in compile_step["run"]


def test_governance_harness_reports_main_push_failures_with_scoped_permissions():
    jobs = workflow("governance-harness.yml")["jobs"]
    assert "permissions" not in jobs["repository-checks"]
    assert "permissions" not in jobs["harness"]

    report = jobs["report-main-failure"]
    assert set(report["needs"]) == {"repository-checks", "harness"}
    assert report["permissions"] == {"contents": "read", "issues": "write"}
    cond = report["if"]
    assert "always()" in cond
    assert "github.event_name == 'push'" in cond
    assert "github.ref == 'refs/heads/main'" in cond
    assert "needs.repository-checks.result != 'success'" in cond
    assert "needs.harness.result != 'success'" in cond

    step = step_by_name(report["steps"], "Open or update nightly failure issue")
    assert "nightly_ci.py report-failure" in step["run"]
    assert "--label nightly" in step["run"]


def test_nightly_full_suite_triggers_permissions_and_concurrency():
    root = workflow("nightly-full-suite.yml")
    assert root["name"] == "nightly-full-suite"
    triggers = root["on"]
    assert "schedule" in triggers
    assert isinstance(triggers["schedule"], list) and len(triggers["schedule"]) >= 1
    assert triggers["schedule"][0].get("cron")
    assert "workflow_dispatch" in triggers
    assert "pull_request" not in triggers
    assert "push" not in triggers

    assert root["permissions"] == {"contents": "read"}
    assert root["concurrency"]["group"] == "nightly-full-suite-${{ github.ref }}"
    assert root["concurrency"]["cancel-in-progress"] == "false"


def test_nightly_full_suite_jobs_and_contracts():
    jobs = workflow("nightly-full-suite.yml")["jobs"]
    assert "permissions" not in jobs["check-needed"]
    assert "permissions" not in jobs["full-suite"]

    check_needed = jobs["check-needed"]
    assert check_needed["outputs"]["run"] == "${{ steps.decide.outputs.run }}"
    decide_step = step_by_name(check_needed["steps"], "Decide whether full suite is needed")
    assert decide_step["id"] == "decide"
    assert "nightly_ci.py should-run" in decide_step["run"]
    assert "--workflow nightly-full-suite.yml" in decide_step["run"]
    assert "--branch main" in decide_step["run"]

    full_suite = jobs["full-suite"]
    assert full_suite["name"] == "full-suite"
    assert full_suite["needs"] == ["check-needed"]
    assert full_suite["if"] == "needs.check-needed.outputs.run == 'true'"
    full_runs = "\n".join(s.get("run", "") for s in full_suite["steps"])
    for expected in (
        '".[all]"',
        "-r docs/alignment-manual/requirements.txt",
        "zsh",
        "python3 tools/validation/check_execution_boundary.py",
        "validate_agent_instructions.py --json",
        "validate_workflow_metadata.py --json",
        "python3 -m tools.deliverables --project . check",
        "ruff check .",
        "python3 -m compileall -q tools docs/alignment-manual/render_manual.py",
        "python3 tools/run_affected_tests.py --all",
    ):
        assert expected in full_runs, f"missing {expected!r} in nightly-full-suite.yml full-suite job"

    suite_step = step_by_name(full_suite["steps"], "Full tool test suite")
    assert suite_step["env"]["CHIRALITY_REQUIRE_LIVE_TESTS"] == "1"

    report = jobs["report-nightly-failure"]
    assert set(report["needs"]) == {"check-needed", "full-suite"}
    assert report["permissions"] == {"contents": "read", "issues": "write"}
    cond = report["if"]
    assert "always()" in cond
    assert "github.ref == 'refs/heads/main'" in cond
    assert "needs.check-needed.result != 'success'" in cond
    assert "needs.full-suite.result != 'success'" in cond
    assert "needs.full-suite.result != 'skipped'" in cond
    step = step_by_name(report["steps"], "Open or update nightly failure issue")
    assert "nightly_ci.py report-failure" in step["run"]
    assert "--label nightly" in step["run"]
