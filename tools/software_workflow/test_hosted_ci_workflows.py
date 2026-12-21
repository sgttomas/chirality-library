"""Contracts for hosted GitHub Actions workflows (narrow PR/main harness, nightly full suite, and failure reporter)."""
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
    group = root["concurrency"]["group"]
    assert "github.event.pull_request.number" in group
    assert "github.run_id" in group
    assert root["concurrency"]["cancel-in-progress"] == "${{ github.event_name == 'pull_request' }}"


def test_governance_harness_single_required_aggregate_and_read_only():
    jobs = workflow("governance-harness.yml")["jobs"]
    assert set(jobs) == {"repository-checks", "harness"}
    assert "permissions" not in jobs["repository-checks"]
    assert "permissions" not in jobs["harness"]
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


def test_both_routes_check_the_full_skill_catalog_and_index_unconditionally():
    for filename, job in (
        ("governance-harness.yml", "repository-checks"),
        ("nightly-full-suite.yml", "full-suite"),
    ):
        steps = workflow(filename)["jobs"][job]["steps"]
        step = step_by_name(steps, "Consumed role and skill package contracts")
        assert "if" not in step and "continue-on-error" not in step
        assert step["run"].splitlines() == [
            "python3 tools/validation/validate_agent_instructions.py --json",
            "python3 tools/validation/validate_skill_metadata.py --json",
        ]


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
    assert "--resolve-base" in route_step["run"]
    assert "if" not in route_step

    # Unconditional safety scans and fast structural validators.
    for name, expected_cmd in [
        ("Declarative execution boundary", "python3 tools/validation/check_execution_boundary.py"),
        ("Unresolved conflict markers", "validate_conflict_markers.py"),
        ("Credential and escaping-link scan", "validate_run_record_leaks.py"),
        ("Deliverable dependency structure", "python3 -m tools.deliverables --project . check"),
        ("CI step warrants", "python3 tools/validation/validate_ci_warrants.py"),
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
    comments_step = step_by_name(steps, "Python comment hygiene")
    assert comments_step["if"] == "steps.route.outputs.has_code == 'true'"
    assert "validate_python_comments.py" in comments_step["run"]

    lint_step = step_by_name(steps, "Python lint (pyflakes and suppression rules)")
    assert lint_step["if"] == "steps.route.outputs.has_code == 'true'"
    assert "ruff check ." in lint_step["run"]

    compile_step = step_by_name(steps, "Python syntax compile check")
    assert compile_step["if"] == "steps.route.outputs.has_code == 'true'"
    assert compile_step["env"]["PYTHONPYCACHEPREFIX"] == "${{ runner.temp }}/library-compile"
    assert "python3 -m compileall -q tools skills docs/alignment-manual/render_manual.py" in compile_step["run"]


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

    assert root["permissions"] == {"contents": "read", "actions": "read"}
    assert root["concurrency"]["group"] == "nightly-full-suite-${{ github.run_id }}"
    assert root["concurrency"]["cancel-in-progress"] == "false"


def test_nightly_full_suite_jobs_and_contracts():
    jobs = workflow("nightly-full-suite.yml")["jobs"]
    assert set(jobs) == {"check-needed", "full-suite"}
    assert "permissions" not in jobs["check-needed"]
    assert "permissions" not in jobs["full-suite"]

    check_needed = jobs["check-needed"]
    assert check_needed["outputs"]["run"] == "${{ steps.decide.outputs.run }}"
    decide_step = step_by_name(check_needed["steps"], "Decide whether full suite is needed")
    assert decide_step["id"] == "decide"
    assert "nightly_ci.py should-run" in decide_step["run"]
    assert "--workflow nightly-full-suite.yml" in decide_step["run"]
    assert "--branch main" in decide_step["run"]
    assert "--run-attempt" in decide_step["run"]
    assert "grep -Eq '^run=(true|false)$'" in decide_step["run"]

    full_suite = jobs["full-suite"]
    assert full_suite["name"] == "full-suite"
    assert full_suite["needs"] == ["check-needed"]
    assert full_suite["if"] == "${{ !cancelled() && !(needs.check-needed.result == 'success' && needs.check-needed.outputs.run == 'false') }}"
    full_runs = "\n".join(s.get("run", "") for s in full_suite["steps"])
    for expected in (
        '".[all]"',
        "-r docs/alignment-manual/requirements.txt",
        "zsh",
        "python3 tools/validation/check_execution_boundary.py",
        "python3 -m tools.deliverables --project . check",
        "python3 tools/validation/validate_ci_warrants.py",
        "python3 tools/validation/validate_python_comments.py --base 4b825dc642cb6eb9a060e54bf8d69288fbee4904 --head HEAD",
        "ruff check .",
        "python3 -m compileall -q tools skills docs/alignment-manual/render_manual.py",
        "python3 tools/run_affected_tests.py --all",
    ):
        assert expected in full_runs, f"missing {expected!r} in nightly-full-suite.yml full-suite job"

    compile_step = step_by_name(full_suite["steps"], "Python syntax compile check")
    assert compile_step["env"]["PYTHONPYCACHEPREFIX"] == "${{ runner.temp }}/library-compile"
    suite_step = step_by_name(full_suite["steps"], "Full tool test suite")
    assert suite_step["env"]["CHIRALITY_REQUIRE_LIVE_TESTS"] == "1"


def test_report_main_ci_failure_workflow_contract():
    root = workflow("report-main-ci-failure.yml")
    assert root["name"] == "report-main-ci-failure"
    triggers = root["on"]
    assert set(triggers) == {"workflow_run"}
    wr = triggers["workflow_run"]
    assert wr["workflows"] == ["governance-harness", "nightly-full-suite"]
    assert wr["types"] == ["completed"]

    assert root["permissions"] == {"contents": "read"}
    assert "concurrency" not in root

    jobs = root["jobs"]
    assert set(jobs) == {"report-failure"}
    report = jobs["report-failure"]
    assert report["permissions"] == {"contents": "read", "actions": "read", "issues": "write"}
    assert report["concurrency"] == {
        "group": "report-main-ci-failure-${{ github.event.workflow_run.head_sha }}",
        "cancel-in-progress": "false",
        "queue": "max",
    }

    cond = report["if"]
    for required_guard in (
        "github.repository == 'sgttomas/chirality-library'",
        "github.event.workflow_run.head_repository.full_name == 'sgttomas/chirality-library'",
        "github.event.workflow_run.head_branch == 'main'",
        "github.event.workflow_run.event == 'push'",
        "github.event.workflow_run.event == 'schedule'",
        "github.event.workflow_run.event == 'workflow_dispatch'",
        "github.event.workflow_run.conclusion != 'success'",
    ):
        assert required_guard in cond, f"missing guard {required_guard!r} in report-main-ci-failure.yml"
    assert "pull_request" not in cond

    step = step_by_name(report["steps"], "Open or update nightly failure issue")
    assert "nightly_ci.py report-failure" in step["run"]
    assert "--run-id" in step["run"]
    assert "--run-attempt" in step["run"]
    assert "--run-conclusion" in step["run"]
    assert "--label nightly" in step["run"]
