"""Unit tests for PR route classification and nightly CI skip/issue reporting helpers."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path
from typing import Any

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import nightly_ci
import select_pr_route

REPO_ROOT = Path(__file__).resolve().parents[2]
SELECT_SCRIPT = Path(__file__).resolve().parent / "select_pr_route.py"
NIGHTLY_SCRIPT = Path(__file__).resolve().parent / "nightly_ci.py"


# ---------------------------------------------------------------------------
# select_pr_route.py tests
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "path",
    [
        "AGENTS.md",
        "README.md",
        "CLAUDE.md",
        "init-prompt.md",
        "LICENSE.md",
        "docs/PRD.md",
        "docs/document-metadata.schema.json",
        "docs/alignment-manual/manual.html",
        "docs/alignment-manual/assets/Figure_1_1.png",
        "workflows/index.json",
        "workflows/review/WORKFLOW.md",
        "agents/AGENT_TASK.md",
        ".agents/skills/researcher/SKILL.md",
        ".agents/skills/researcher/execution.json",
        "execution/PKG-01/DEL-01-01/ScopeOfWork.md",
        "execution/PKG-01/DEL-01-01/deliverable.yaml",
        "execution/_Decomposition/checkpoint_snapshots/snap/ACCEPTED_MANIFEST.csv",
        "execution/_ScopeChange/SCA-20261101/amendment.patch",
        "tools/deliverables/README.md",
        "tools/software_workflow/README.md",
    ],
)
def test_select_pr_route_document_only_paths(path: str):
    decision = select_pr_route.classify_paths([path])
    assert decision["has_code"] is False, path
    assert decision["code_paths"] == []
    assert decision["reason"] == "document-only"


@pytest.mark.parametrize(
    "path",
    [
        "tools/deliverables/cli.py",
        "tools/software_workflow/nightly_ci.py",
        "tools/software_workflow/select_pr_route.py",
        "tools/tools-test-routing.json",
        "tools/EXTERNAL_TOOLS.md",
        "tools/REGISTRY.md",
        "tools/README.md",
        "tools/a/b/README.md",
        "tools/drawing_extract/vision_ocr.swift",
        "tools/workflow_runtime/fixtures/app_workflow_reader.rs",
        "tools/scaffolding/write_status.sh",
        ".github/workflows/governance-harness.yml",
        ".github/workflows/nightly-full-suite.yml",
        ".github/actions/restore-build-cache/action.yml",
        "pyproject.toml",
        "docs/alignment-manual/requirements.txt",
        "docs/alignment-manual/render_manual.py",
        "workflows/data-app-spec/tools/check_spec.py",
        "scripts/helper.bash",
        "scripts/helper.zsh",
        "pkg/mod.pyi",
        "pkg/mod.pyw",
        "frontend/app.ts",
        "frontend/app.js",
        "Dockerfile",
        "Makefile",
        "uv.lock",
        "setup.cfg",
        "pytest.ini",
        ".gitignore",
        "unknown-dir/mystery.bin",
    ],
)
def test_select_pr_route_code_and_unclassified_paths_fail_open(path: str):
    decision = select_pr_route.classify_paths([path])
    assert decision["has_code"] is True, path
    assert decision["code_paths"] == [path]


def test_select_pr_route_mixed_doc_and_code_takes_code_route():
    decision = select_pr_route.classify_paths([
        "AGENTS.md",
        "tools/deliverables/README.md",
        "tools/deliverables/cli.py",
        "docs/PRD.md",
    ])
    assert decision["has_code"] is True
    assert decision["code_paths"] == ["tools/deliverables/cli.py"]


def test_select_pr_route_empty_paths_is_doc_only():
    decision = select_pr_route.classify_paths([])
    assert decision["has_code"] is False
    assert decision["reason"] == "no-changed-paths"


def test_select_pr_route_all_and_workflow_dispatch_force_code():
    assert select_pr_route.decide_route(all_checks=True)["has_code"] is True
    assert select_pr_route.decide_route(event="workflow_dispatch")["has_code"] is True


@pytest.mark.parametrize(
    "base",
    [
        None,
        "",
        "0000000000000000000000000000000000000000",
        "0000000",
        "nonexistent-ref-for-test-99999",
    ],
)
def test_select_pr_route_missing_zero_or_invalid_base_fails_open(base: str | None):
    decision = select_pr_route.decide_route(base=base, head="HEAD", event="push")
    assert decision["has_code"] is True


def test_select_pr_route_cli_writes_github_output_and_json(tmp_path: Path):
    out_file = tmp_path / "github_output.txt"
    proc = subprocess.run(
        [
            sys.executable,
            str(SELECT_SCRIPT),
            "--paths",
            "AGENTS.md",
            "tools/deliverables/README.md",
            "--github-output",
            str(out_file),
        ],
        capture_output=True,
        text=True,
        check=True,
        cwd=REPO_ROOT,
    )
    payload = json.loads(proc.stdout)
    assert payload["has_code"] is False
    assert out_file.read_text(encoding="utf-8").strip() == "has_code=false"

    out_file.write_text("", encoding="utf-8")
    proc2 = subprocess.run(
        [
            sys.executable,
            str(SELECT_SCRIPT),
            "--paths",
            ".github/workflows/governance-harness.yml",
            "--github-output",
            str(out_file),
        ],
        capture_output=True,
        text=True,
        check=True,
        cwd=REPO_ROOT,
    )
    payload2 = json.loads(proc2.stdout)
    assert payload2["has_code"] is True
    assert out_file.read_text(encoding="utf-8").strip() == "has_code=true"


def test_select_pr_route_real_git_diffs_three_dot_and_two_dot(tmp_path: Path):
    def git(*args: str) -> str:
        return subprocess.check_output(["git", "-C", str(tmp_path), *args], text=True).strip()

    git("init", "-b", "main")
    git("config", "user.name", "Test")
    git("config", "user.email", "test@example.com")

    (tmp_path / "AGENTS.md").write_text("v1\n", encoding="utf-8")
    git("add", "AGENTS.md")
    git("commit", "-m", "init")
    c1 = git("rev-parse", "HEAD")

    (tmp_path / "AGENTS.md").write_text("v2\n", encoding="utf-8")
    git("add", "AGENTS.md")
    git("commit", "-m", "doc change")
    c2 = git("rev-parse", "HEAD")

    # Push two-dot on doc-only change.
    doc_push = select_pr_route.decide_route(base=c1, head=c2, event="push", repo_root=tmp_path)
    assert doc_push["has_code"] is False
    assert doc_push["paths"] == ["AGENTS.md"]

    # PR three-dot on doc-only change.
    doc_pr = select_pr_route.decide_route(base=c1, head=c2, event="pull_request", repo_root=tmp_path)
    assert doc_pr["has_code"] is False

    # Add a Python tool file in c3.
    (tmp_path / "tools" / "demo").mkdir(parents=True)
    (tmp_path / "tools" / "demo" / "run.py").write_text("print('hi')\n", encoding="utf-8")
    git("add", "tools/demo/run.py")
    git("commit", "-m", "add tool")
    c3 = git("rev-parse", "HEAD")

    code_push = select_pr_route.decide_route(base=c2, head=c3, event="push", repo_root=tmp_path)
    assert code_push["has_code"] is True
    assert code_push["code_paths"] == ["tools/demo/run.py"]


# ---------------------------------------------------------------------------
# nightly_ci.py helpers and fake transport
# ---------------------------------------------------------------------------


class FakeTransport:
    """In-memory programmable HTTP transport for testing GitHubClient without network."""

    def __init__(self, handler):
        self.handler = handler
        self.calls: list[dict[str, Any]] = []

    def __call__(
        self,
        method: str,
        url: str,
        headers: dict[str, str],
        body: bytes | None,
        timeout: float,
    ) -> nightly_ci.HTTPResponse:
        parsed_body = json.loads(body.decode("utf-8")) if body else None
        self.calls.append({"method": method, "url": url, "headers": headers, "body": parsed_body})
        return self.handler(method, url, headers, parsed_body)


def json_response(status: int, payload: Any, headers: dict[str, str] | None = None) -> nightly_ci.HTTPResponse:
    return nightly_ci.HTTPResponse(
        status=status,
        headers={k.lower(): v for k, v in (headers or {}).items()},
        body=json.dumps(payload).encode("utf-8"),
    )


def make_runs_and_jobs_client(
    pages: dict[str, tuple[list[dict[str, Any]], str | None]],
    jobs_by_run: dict[int, list[dict[str, Any]]],
) -> tuple[nightly_ci.GitHubClient, FakeTransport]:
    def handler(method: str, url: str, headers: dict[str, str], body: Any) -> nightly_ci.HTTPResponse:
        assert method == "GET"
        if url in pages:
            runs, next_link = pages[url]
            hdrs = {"Link": f'<{next_link}>; rel="next"'} if next_link else {}
            return json_response(200, {"workflow_runs": runs}, hdrs)
        for run_id, jobs in jobs_by_run.items():
            if url.endswith(f"/actions/runs/{run_id}/jobs?per_page=100"):
                return json_response(200, {"jobs": jobs})
        raise AssertionError(f"Unexpected URL: {url}")

    transport = FakeTransport(handler)
    return nightly_ci.GitHubClient(token="fake-token", transport=transport), transport


RUNS_PAGE_1 = (
    "https://api.github.com/repos/org/repo/actions/workflows/"
    "nightly-full-suite.yml/runs?branch=main&status=completed&per_page=100"
)
RUNS_PAGE_2 = RUNS_PAGE_1 + "&page=2"


# ---------------------------------------------------------------------------
# nightly_ci.py should-run tests
# ---------------------------------------------------------------------------


def test_should_run_workflow_dispatch_never_skips_and_makes_no_api_calls():
    def fail_if_called(*args: Any):
        raise AssertionError("workflow_dispatch should not query GitHub API")

    client = nightly_ci.GitHubClient(token="tok", transport=FakeTransport(fail_if_called))
    decision = nightly_ci.should_run_nightly(
        client,
        repo="org/repo",
        workflow="nightly-full-suite.yml",
        branch="main",
        head_sha="a" * 40,
        event="workflow_dispatch",
    )
    assert decision["run"] is True


def test_should_run_skips_when_latest_full_run_passed_at_same_head():
    sha = "a" * 40
    client, _ = make_runs_and_jobs_client(
        {RUNS_PAGE_1: ([{"id": 10, "head_sha": sha, "conclusion": "success"}], None)},
        {10: [{"name": "check-needed", "conclusion": "success"}, {"name": "full-suite", "conclusion": "success"}]},
    )
    decision = nightly_ci.should_run_nightly(
        client,
        repo="org/repo",
        workflow="nightly-full-suite.yml",
        branch="main",
        head_sha=sha,
        event="schedule",
    )
    assert decision["run"] is False
    assert decision["matched_run_id"] == 10


def test_should_run_pass_then_skip_still_skips_on_same_head():
    sha = "a" * 40
    client, _ = make_runs_and_jobs_client(
        {
            RUNS_PAGE_1: (
                [
                    {"id": 12, "head_sha": sha, "conclusion": "success"},
                    {"id": 11, "head_sha": sha, "conclusion": "success"},
                    {"id": 10, "head_sha": sha, "conclusion": "success"},
                ],
                None,
            )
        },
        {
            12: [{"name": "check-needed", "conclusion": "success"}, {"name": "full-suite", "conclusion": "skipped"}],
            11: [{"name": "check-needed", "conclusion": "success"}, {"name": "full-suite", "conclusion": "skipped"}],
            10: [{"name": "check-needed", "conclusion": "success"}, {"name": "full-suite", "conclusion": "success"}],
        },
    )
    decision = nightly_ci.should_run_nightly(
        client,
        repo="org/repo",
        workflow="nightly-full-suite.yml",
        branch="main",
        head_sha=sha,
        event="schedule",
    )
    assert decision["run"] is False
    assert decision["matched_run_id"] == 10


@pytest.mark.parametrize("bad_conclusion", ["failure", "cancelled", "timed_out"])
def test_should_run_pass_then_non_passing_on_same_head_reruns(bad_conclusion: str):
    sha = "a" * 40
    client, transport = make_runs_and_jobs_client(
        {
            RUNS_PAGE_1: (
                [
                    {"id": 20, "head_sha": sha, "conclusion": bad_conclusion},
                    {"id": 10, "head_sha": sha, "conclusion": "success"},
                ],
                None,
            )
        },
        {
            20: [{"name": "check-needed", "conclusion": "success"}, {"name": "full-suite", "conclusion": bad_conclusion}],
            10: [{"name": "check-needed", "conclusion": "success"}, {"name": "full-suite", "conclusion": "success"}],
        },
    )
    decision = nightly_ci.should_run_nightly(
        client,
        repo="org/repo",
        workflow="nightly-full-suite.yml",
        branch="main",
        head_sha=sha,
        event="schedule",
    )
    assert decision["run"] is True
    assert decision["matched_run_id"] == 20
    # Stopped immediately on first finished full run; never inspected run 10.
    assert not any("/runs/10/jobs" in c["url"] for c in transport.calls)


def test_should_run_failure_then_pass_skips_on_same_head():
    sha = "a" * 40
    client, transport = make_runs_and_jobs_client(
        {
            RUNS_PAGE_1: (
                [
                    {"id": 21, "head_sha": sha, "conclusion": "success"},
                    {"id": 20, "head_sha": sha, "conclusion": "failure"},
                ],
                None,
            )
        },
        {
            21: [{"name": "check-needed", "conclusion": "success"}, {"name": "full-suite", "conclusion": "success"}],
            20: [{"name": "check-needed", "conclusion": "success"}, {"name": "full-suite", "conclusion": "failure"}],
        },
    )
    decision = nightly_ci.should_run_nightly(
        client,
        repo="org/repo",
        workflow="nightly-full-suite.yml",
        branch="main",
        head_sha=sha,
        event="schedule",
    )
    assert decision["run"] is False
    assert decision["matched_run_id"] == 21
    assert not any("/runs/20/jobs" in c["url"] for c in transport.calls)


def test_should_run_new_head_runs_full_suite():
    old_sha = "a" * 40
    new_sha = "b" * 40
    client, _ = make_runs_and_jobs_client(
        {RUNS_PAGE_1: ([{"id": 30, "head_sha": old_sha, "conclusion": "success"}], None)},
        {30: [{"name": "full-suite", "conclusion": "success"}]},
    )
    decision = nightly_ci.should_run_nightly(
        client,
        repo="org/repo",
        workflow="nightly-full-suite.yml",
        branch="main",
        head_sha=new_sha,
        event="schedule",
    )
    assert decision["run"] is True
    assert decision["matched_head_sha"] == old_sha


def test_should_run_no_prior_full_run_runs():
    sha = "a" * 40
    client, _ = make_runs_and_jobs_client(
        {RUNS_PAGE_1: ([{"id": 40, "head_sha": sha, "conclusion": "success"}], None)},
        {40: [{"name": "check-needed", "conclusion": "success"}, {"name": "full-suite", "conclusion": "skipped"}]},
    )
    decision = nightly_ci.should_run_nightly(
        client,
        repo="org/repo",
        workflow="nightly-full-suite.yml",
        branch="main",
        head_sha=sha,
        event="schedule",
    )
    assert decision["run"] is True
    assert decision["matched_run_id"] is None


def test_should_run_excludes_current_run_id():
    sha = "a" * 40
    client, transport = make_runs_and_jobs_client(
        {
            RUNS_PAGE_1: (
                [
                    {"id": 999, "head_sha": sha, "conclusion": "success"},
                    {"id": 998, "head_sha": sha, "conclusion": "failure"},
                ],
                None,
            )
        },
        {
            999: [{"name": "full-suite", "conclusion": "success"}],
            998: [{"name": "full-suite", "conclusion": "failure"}],
        },
    )
    decision = nightly_ci.should_run_nightly(
        client,
        repo="org/repo",
        workflow="nightly-full-suite.yml",
        branch="main",
        head_sha=sha,
        event="schedule",
        current_run_id="999",
    )
    assert decision["run"] is True
    assert decision["matched_run_id"] == 998
    assert not any("/runs/999/jobs" in c["url"] for c in transport.calls)


def test_should_run_paginates_across_skipped_runs_via_link_header():
    sha = "c" * 40
    client, transport = make_runs_and_jobs_client(
        {
            RUNS_PAGE_1: ([{"id": 51, "head_sha": sha, "conclusion": "success"}], RUNS_PAGE_2),
            RUNS_PAGE_2: ([{"id": 50, "head_sha": sha, "conclusion": "success"}], None),
        },
        {
            51: [{"name": "full-suite", "conclusion": "skipped"}],
            50: [{"name": "full-suite", "conclusion": "success"}],
        },
    )
    decision = nightly_ci.should_run_nightly(
        client,
        repo="org/repo",
        workflow="nightly-full-suite.yml",
        branch="main",
        head_sha=sha,
        event="schedule",
    )
    assert decision["run"] is False
    assert decision["matched_run_id"] == 50
    assert any(c["url"] == RUNS_PAGE_2 for c in transport.calls)


def test_should_run_requires_both_workflow_and_job_success():
    sha = "d" * 40
    client, _ = make_runs_and_jobs_client(
        {RUNS_PAGE_1: ([{"id": 60, "head_sha": sha, "conclusion": "failure"}], None)},
        {60: [{"name": "full-suite", "conclusion": "success"}]},
    )
    decision = nightly_ci.should_run_nightly(
        client,
        repo="org/repo",
        workflow="nightly-full-suite.yml",
        branch="main",
        head_sha=sha,
        event="schedule",
    )
    assert decision["run"] is True


def test_should_run_api_error_fails_open():
    def error_handler(method: str, url: str, headers: dict[str, str], body: Any) -> nightly_ci.HTTPResponse:
        return json_response(503, {"message": "Service Unavailable"})

    client = nightly_ci.GitHubClient(token="tok", transport=FakeTransport(error_handler))
    decision = nightly_ci.should_run_nightly(
        client,
        repo="org/repo",
        workflow="nightly-full-suite.yml",
        branch="main",
        head_sha="e" * 40,
        event="schedule",
    )
    assert decision["run"] is True
    assert decision["reason"].startswith("api-error-fail-open:")


def test_should_run_cli_writes_github_output_on_dispatch(tmp_path: Path):
    out_file = tmp_path / "output.txt"
    proc = subprocess.run(
        [
            sys.executable,
            str(NIGHTLY_SCRIPT),
            "should-run",
            "--repo",
            "org/repo",
            "--workflow",
            "nightly-full-suite.yml",
            "--branch",
            "main",
            "--head-sha",
            "f" * 40,
            "--event",
            "workflow_dispatch",
            "--github-output",
            str(out_file),
        ],
        capture_output=True,
        text=True,
        check=True,
        cwd=REPO_ROOT,
    )
    assert json.loads(proc.stdout)["run"] is True
    assert out_file.read_text(encoding="utf-8").strip() == "run=true"


# ---------------------------------------------------------------------------
# nightly_ci.py report-failure tests
# ---------------------------------------------------------------------------


def test_parse_failed_jobs_supports_needs_json_and_csv():
    needs_json = json.dumps({
        "check-needed": {"result": "success"},
        "full-suite": {"result": "failure"},
    })
    assert nightly_ci.parse_failed_jobs(needs_json) == {"full-suite": "failure"}
    assert nightly_ci.parse_failed_jobs("repository-checks=failure,harness=failure") == {
        "repository-checks": "failure",
        "harness": "failure",
    }


def test_report_failure_creates_label_and_opens_new_issue():
    sha = "1234567890abcdef1234567890abcdef12345678"

    def handler(method: str, url: str, headers: dict[str, str], body: Any) -> nightly_ci.HTTPResponse:
        if method == "GET" and url.endswith("/repos/org/repo/labels/nightly"):
            return json_response(404, {"message": "Not Found"})
        if method == "POST" and url.endswith("/repos/org/repo/labels"):
            assert body["name"] == "nightly"
            return json_response(201, {"name": "nightly"})
        if method == "GET" and "/repos/org/repo/issues?" in url:
            # Include a PR with matching SHA (must be ignored) and an issue for another SHA.
            return json_response(
                200,
                [
                    {"number": 1, "title": f"PR {sha}", "body": sha, "pull_request": {}},
                    {"number": 2, "title": "other", "body": f"Commit: {'0' * 40}"},
                ],
            )
        if method == "POST" and url.endswith("/repos/org/repo/issues"):
            assert body["labels"] == ["nightly"]
            assert sha[:7] in body["title"]
            assert sha in body["body"]
            assert "governance-harness" in body["body"]
            assert "https://github.com/org/repo/actions/runs/42" in body["body"]
            assert "`repository-checks`: failure" in body["body"]
            return json_response(201, {"number": 77, "html_url": "https://github.com/org/repo/issues/77"})
        raise AssertionError(f"Unexpected request: {method} {url}")

    transport = FakeTransport(handler)
    client = nightly_ci.GitHubClient(token="tok", transport=transport)
    result = nightly_ci.report_main_failure(
        client,
        repo="org/repo",
        sha=sha,
        workflow="governance-harness",
        run_url="https://github.com/org/repo/actions/runs/42",
        failed_jobs={"repository-checks": "failure"},
        label="nightly",
    )
    assert result["action"] == "created"
    assert result["label_created"] is True
    assert result["issue_number"] == 77


def test_report_failure_tolerates_422_label_race_and_comments_on_paginated_existing_issue():
    sha = "abcdef1234567890abcdef1234567890abcdef12"
    issues_p1 = "https://api.github.com/repos/org/repo/issues?state=open&labels=nightly&per_page=100"
    issues_p2 = issues_p1 + "&page=2"

    def handler(method: str, url: str, headers: dict[str, str], body: Any) -> nightly_ci.HTTPResponse:
        if method == "GET" and url.endswith("/repos/org/repo/labels/nightly"):
            return json_response(404, {"message": "Not Found"})
        if method == "POST" and url.endswith("/repos/org/repo/labels"):
            return json_response(422, {"message": "Validation Failed", "errors": [{"code": "already_exists"}]})
        if method == "GET" and url == issues_p1:
            return json_response(
                200,
                [{"number": 10, "title": "other", "body": f"Commit: {'9' * 40}"}],
                {"Link": f'<{issues_p2}>; rel="next"'},
            )
        if method == "GET" and url == issues_p2:
            return json_response(
                200,
                [
                    {
                        "number": 88,
                        "title": f"main failure (governance-harness): {sha[:7]}",
                        "body": f"- Commit: {sha}\n",
                        "html_url": "https://github.com/org/repo/issues/88",
                    }
                ],
            )
        if method == "POST" and url.endswith("/repos/org/repo/issues/88/comments"):
            assert sha in body["body"]
            assert "nightly-full-suite" in body["body"]
            assert "`full-suite`: failure" in body["body"]
            return json_response(
                201,
                {"html_url": "https://github.com/org/repo/issues/88#issuecomment-1"},
            )
        raise AssertionError(f"Unexpected request: {method} {url}")

    transport = FakeTransport(handler)
    client = nightly_ci.GitHubClient(token="tok", transport=transport)
    result = nightly_ci.report_main_failure(
        client,
        repo="org/repo",
        sha=sha,
        workflow="nightly-full-suite",
        run_url="https://github.com/org/repo/actions/runs/99",
        failed_jobs={"full-suite": "failure"},
        label="nightly",
    )
    assert result["action"] == "commented"
    assert result["label_created"] is False
    assert result["issue_number"] == 88
    assert result["comment_url"] == "https://github.com/org/repo/issues/88#issuecomment-1"
    # Must NOT have created a duplicate issue.
    assert not any(c["method"] == "POST" and c["url"].endswith("/repos/org/repo/issues") for c in transport.calls)
