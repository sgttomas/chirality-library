#!/usr/bin/env python3
"""Helpers for scheduled nightly full-suite skip decisions and main-branch failure issues.

Subcommands:
  should-run      Decide whether `nightly-full-suite.yml` must execute on `main`.
  report-failure  Open or update a `nightly`-labelled issue for a non-passing `main` run.

Uses Python standard library only (`urllib.request`) and supports dependency
injection for offline unit testing.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Iterator

DEFAULT_API_BASE = "https://api.github.com"
DEFAULT_LABEL = "nightly"
DEFAULT_LABEL_COLOR = "b60205"
DEFAULT_LABEL_DESCRIPTION = "Non-passing check or nightly full suite run on main"
DEFAULT_CHECK_JOB = "check-needed"
DEFAULT_FULL_SUITE_JOB = "full-suite"
NEXT_LINK_RE = re.compile(r'<([^>]+)>;\s*rel="next"')


class GitHubAPIError(RuntimeError):
    """Raised on HTTP, transport, or malformed payload failure from the GitHub REST API."""

    def __init__(self, message: str, *, status: int | None = None, body: str = "") -> None:
        super().__init__(message)
        self.status = status
        self.body = body


@dataclass(frozen=True)
class HTTPResponse:
    status: int
    headers: dict[str, str]
    body: bytes

    def json(self) -> Any:
        if not self.body:
            return None
        try:
            return json.loads(self.body.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise GitHubAPIError(f"Invalid JSON payload: {exc}") from exc


def _default_transport(
    method: str,
    url: str,
    headers: dict[str, str],
    body: bytes | None,
    timeout: float,
) -> HTTPResponse:
    request = urllib.request.Request(url, data=body, headers=headers, method=method)
    try:
        with urllib.request.urlopen(request, timeout=timeout) as resp:
            resp_headers = {k.lower(): v for k, v in resp.headers.items()}
            return HTTPResponse(status=resp.status, headers=resp_headers, body=resp.read())
    except urllib.error.HTTPError as exc:
        err_body = exc.read() if exc.fp is not None else b""
        resp_headers = {k.lower(): v for k, v in exc.headers.items()} if exc.headers else {}
        return HTTPResponse(status=exc.code, headers=resp_headers, body=err_body)
    except urllib.error.URLError as exc:
        raise GitHubAPIError(f"transport error for {method} {url}: {exc}") from exc


def parse_next_link(link_header: str | None) -> str | None:
    """Extract the `rel=\"next\"` URL from a GitHub Link header, if present."""
    if not link_header:
        return None
    match = NEXT_LINK_RE.search(link_header)
    return match.group(1) if match else None


def _parse_iso_timestamp(raw: Any) -> datetime:
    if not isinstance(raw, str) or not raw.strip():
        return datetime.min.replace(tzinfo=timezone.utc)
    text = raw.strip()
    if text.endswith("Z"):
        text = text[:-1] + "+00:00"
    try:
        parsed = datetime.fromisoformat(text)
    except ValueError:
        return datetime.min.replace(tzinfo=timezone.utc)
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed.astimezone(timezone.utc)


def _as_int(raw: Any, default: int = 0) -> int:
    try:
        return int(raw)
    except (TypeError, ValueError):
        return default


class GitHubClient:
    """Minimal GitHub REST API client using stdlib urllib."""

    def __init__(
        self,
        *,
        token: str | None = None,
        api_base: str = DEFAULT_API_BASE,
        timeout: float = 20.0,
        transport: Callable[[str, str, dict[str, str], bytes | None, float], HTTPResponse] | None = None,
    ) -> None:
        self.token = token
        self.api_base = api_base.rstrip("/")
        self.timeout = timeout
        self._transport = transport or _default_transport

    def _headers(self, *, has_body: bool) -> dict[str, str]:
        headers = {
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "chirality-library-nightly-ci",
        }
        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"
        if has_body:
            headers["Content-Type"] = "application/json"
        return headers

    def _resolve_url(self, path_or_url: str) -> str:
        if path_or_url.startswith(("http://", "https://")):
            return path_or_url
        if not path_or_url.startswith("/"):
            path_or_url = "/" + path_or_url
        return f"{self.api_base}{path_or_url}"

    def request(
        self,
        method: str,
        path_or_url: str,
        *,
        payload: dict[str, Any] | None = None,
        allowed_statuses: tuple[int, ...] = (200, 201),
    ) -> HTTPResponse:
        url = self._resolve_url(path_or_url)
        body = json.dumps(payload).encode("utf-8") if payload is not None else None
        resp = self._transport(method, url, self._headers(has_body=body is not None), body, self.timeout)
        if resp.status not in allowed_statuses:
            text = resp.body.decode("utf-8", errors="replace")
            raise GitHubAPIError(
                f"GitHub API {method} {url} returned HTTP {resp.status}: {text[:300]}",
                status=resp.status,
                body=text,
            )
        return resp

    def iter_paginated(self, path_or_url: str, *, items_key: str | None = None) -> Iterator[dict[str, Any]]:
        """Lazily yield validated dict items across RFC 5988 `Link: rel=\"next\"` pages."""
        next_url: str | None = self._resolve_url(path_or_url)
        visited: set[str] = set()
        while next_url and next_url not in visited:
            visited.add(next_url)
            resp = self.request("GET", next_url, allowed_statuses=(200,))
            data = resp.json()
            if items_key is not None:
                if not isinstance(data, dict):
                    raise GitHubAPIError(
                        f"Expected JSON object with {items_key!r} from {next_url}, got {type(data).__name__}"
                    )
                if items_key not in data:
                    raise GitHubAPIError(f"Missing expected key {items_key!r} in payload from {next_url}")
                items = data[items_key]
            else:
                items = data
            if not isinstance(items, list):
                raise GitHubAPIError(f"Expected list payload from {next_url}, got {type(items).__name__}")
            for index, item in enumerate(items):
                if not isinstance(item, dict):
                    raise GitHubAPIError(
                        f"Expected object entry at index {index} from {next_url}, got {type(item).__name__}"
                    )
                yield item
            next_url = parse_next_link(resp.headers.get("link"))


def _fetch_run_jobs(client: GitHubClient, *, repo: str, run_id: Any) -> list[dict[str, Any]]:
    jobs_path = f"/repos/{repo}/actions/runs/{run_id}/jobs?per_page=100"
    return list(client.iter_paginated(jobs_path, items_key="jobs"))


def _is_intentional_schedule_skip(
    run: dict[str, Any],
    jobs: list[dict[str, Any]],
    *,
    check_job_name: str = DEFAULT_CHECK_JOB,
    full_job_name: str = DEFAULT_FULL_SUITE_JOB,
) -> bool:
    """True ONLY when a successful scheduled run explicitly skipped `full-suite`."""
    if run.get("event") != "schedule" or run.get("conclusion") != "success":
        return False

    by_name = {job.get("name"): job for job in jobs if isinstance(job.get("name"), str)}
    check_job = by_name.get(check_job_name)
    full_job = by_name.get(full_job_name)
    if check_job is None or full_job is None:
        return False
    if check_job.get("conclusion") != "success":
        return False
    if full_job.get("conclusion") != "skipped":
        return False
    for job in jobs:
        if job.get("conclusion") not in ("success", "skipped"):
            return False
    return True


def _run_completion_key(run: dict[str, Any], jobs: list[dict[str, Any]] | None = None) -> tuple[datetime, int, int]:
    """Sort key representing when the latest attempt of `run` completed."""
    timestamps: list[datetime] = []
    if jobs:
        for job in jobs:
            ts = _parse_iso_timestamp(job.get("completed_at"))
            if ts > datetime.min.replace(tzinfo=timezone.utc):
                timestamps.append(ts)
    for field in ("updated_at", "run_started_at", "created_at"):
        ts = _parse_iso_timestamp(run.get(field))
        if ts > datetime.min.replace(tzinfo=timezone.utc):
            timestamps.append(ts)
            break
    completed_at = max(timestamps) if timestamps else datetime.min.replace(tzinfo=timezone.utc)
    return (completed_at, _as_int(run.get("run_attempt"), 1), _as_int(run.get("id"), 0))


def should_run_nightly(
    client: GitHubClient,
    *,
    repo: str,
    workflow: str,
    branch: str,
    head_sha: str,
    event: str,
    current_run_id: str | int | None = None,
    job_name: str = DEFAULT_FULL_SUITE_JOB,
    check_job_name: str = DEFAULT_CHECK_JOB,
) -> dict[str, Any]:
    """Return decision dict with `run` (bool) and diagnostic fields.

    Skips (`run=False`) ONLY when:
    - `event == 'schedule'`, AND
    - the most recently finished non-skipped run on `branch` (ordered by attempt
      completion time, ignoring only successful scheduled runs whose `check-needed`
      succeeded and explicitly skipped `full-suite`) ran at `head_sha` and passed
      (`run.conclusion == 'success'` and `full-suite.conclusion == 'success'`).

    Any dispatch event, missing/mismatched head, cancelled/failed/timed-out
    latest run, or API/payload error fails open to `run=True`.
    """
    if event != "schedule":
        return {
            "run": True,
            "reason": f"{event} always runs full suite",
            "head_sha": head_sha,
            "matched_run_id": None,
            "matched_head_sha": None,
            "matched_conclusion": None,
            "matched_job_conclusion": None,
        }

    if not head_sha:
        return {
            "run": True,
            "reason": "missing head_sha; failing open",
            "head_sha": head_sha,
            "matched_run_id": None,
            "matched_head_sha": None,
            "matched_conclusion": None,
            "matched_job_conclusion": None,
        }

    current_id_str = str(current_run_id) if current_run_id is not None and str(current_run_id) != "" else None
    quoted_workflow = urllib.parse.quote(workflow, safe="")
    query = urllib.parse.urlencode({"branch": branch, "status": "completed", "per_page": 100})
    runs_path = f"/repos/{repo}/actions/workflows/{quoted_workflow}/runs?{query}"

    try:
        completed_runs = [
            run
            for run in client.iter_paginated(runs_path, items_key="workflow_runs")
            if current_id_str is None or str(run.get("id")) != current_id_str
        ]
        # Order by attempt completion time descending so an older-created run that
        # was re-run later is evaluated ahead of an earlier-finished run.
        completed_runs.sort(key=lambda r: _run_completion_key(r), reverse=True)

        best_candidate: tuple[tuple[datetime, int, int], dict[str, Any], list[dict[str, Any]]] | None = None
        for run in completed_runs:
            prelim_key = _run_completion_key(run)
            # Once we have a non-skipped candidate whose refined completion time is
            # strictly newer than this run's updated_at (and all subsequent runs),
            # earlier runs cannot overtake it.
            if best_candidate is not None and prelim_key[0] < best_candidate[0][0]:
                break

            run_id = run.get("id")
            if run_id is None:
                raise GitHubAPIError("Workflow run entry missing 'id'")
            jobs = _fetch_run_jobs(client, repo=repo, run_id=run_id)
            if _is_intentional_schedule_skip(
                run,
                jobs,
                check_job_name=check_job_name,
                full_job_name=job_name,
            ):
                continue

            refined_key = _run_completion_key(run, jobs)
            if best_candidate is None or refined_key > best_candidate[0]:
                best_candidate = (refined_key, run, jobs)

        if best_candidate is not None:
            _, run, jobs = best_candidate
            run_id = run.get("id")
            run_head = run.get("head_sha")
            run_conclusion = run.get("conclusion")
            full_job = next((j for j in jobs if j.get("name") == job_name), None)
            job_conclusion = full_job.get("conclusion") if full_job is not None else None
            passed_at_head = (
                run_head == head_sha
                and run_conclusion == "success"
                and job_conclusion == "success"
            )
            if passed_at_head:
                reason = f"latest finished full run {run_id} passed at {head_sha}"
            elif run_head != head_sha:
                reason = (
                    f"latest finished full run {run_id} was at {run_head}, "
                    f"not current head {head_sha}"
                )
            else:
                reason = (
                    f"latest finished full run {run_id} at {head_sha} did not pass "
                    f"(run={run_conclusion}, {job_name}={job_conclusion})"
                )
            return {
                "run": not passed_at_head,
                "reason": reason,
                "head_sha": head_sha,
                "matched_run_id": run_id,
                "matched_head_sha": run_head,
                "matched_conclusion": run_conclusion,
                "matched_job_conclusion": job_conclusion,
            }
    except (GitHubAPIError, OSError, ValueError, KeyError, TypeError) as exc:
        print(f"[nightly-ci] API error checking prior runs; failing open: {exc}", file=sys.stderr)
        return {
            "run": True,
            "reason": f"api-error-fail-open: {exc}",
            "head_sha": head_sha,
            "matched_run_id": None,
            "matched_head_sha": None,
            "matched_conclusion": None,
            "matched_job_conclusion": None,
        }

    return {
        "run": True,
        "reason": "no prior finished full run found",
        "head_sha": head_sha,
        "matched_run_id": None,
        "matched_head_sha": None,
        "matched_conclusion": None,
        "matched_job_conclusion": None,
    }


def parse_failed_jobs(raw: str) -> dict[str, str]:
    """Parse `--failed-jobs` from `${{ toJSON(needs) }}`, JSON dict, or `job=state,...`."""
    text = raw.strip()
    if not text:
        return {}
    if text.startswith("{"):
        parsed = json.loads(text)
        if not isinstance(parsed, dict):
            raise ValueError("JSON --failed-jobs must be an object")
        all_states: dict[str, str] = {}
        failing: dict[str, str] = {}
        for job_name, value in parsed.items():
            if isinstance(value, dict):
                state = str(value.get("result", "unknown"))
            else:
                state = str(value)
            all_states[str(job_name)] = state
            if state not in ("success", "skipped"):
                failing[str(job_name)] = state
        return failing or all_states

    jobs: dict[str, str] = {}
    for entry in text.split(","):
        item = entry.strip()
        if not item:
            continue
        if "=" in item:
            name, state = item.split("=", 1)
            jobs[name.strip()] = state.strip()
        else:
            jobs[item] = "failure"
    return jobs


def fetch_non_passing_jobs(
    client: GitHubClient,
    *,
    repo: str,
    run_id: str | int,
    run_conclusion: str | None = None,
) -> dict[str, str]:
    """Query `/actions/runs/{run_id}/jobs` and return non-passing jobs (or workflow conclusion)."""
    jobs = _fetch_run_jobs(client, repo=repo, run_id=run_id)
    non_passing: dict[str, str] = {}
    for job in jobs:
        name = str(job.get("name") or f"job-{job.get('id', 'unknown')}")
        conclusion = job.get("conclusion") or job.get("status") or "unknown"
        if conclusion not in ("success", "skipped"):
            non_passing[name] = str(conclusion)
    if non_passing:
        return non_passing
    return {"workflow_run": str(run_conclusion or "non-success")}


def ensure_label(client: GitHubClient, *, repo: str, label: str) -> bool:
    """Ensure `label` exists in `repo`. Returns True if created, False if already present."""
    quoted_label = urllib.parse.quote(label, safe="")
    check = client.request(
        "GET",
        f"/repos/{repo}/labels/{quoted_label}",
        allowed_statuses=(200, 404),
    )
    if check.status == 200:
        return False

    created = client.request(
        "POST",
        f"/repos/{repo}/labels",
        payload={
            "name": label,
            "color": DEFAULT_LABEL_COLOR,
            "description": DEFAULT_LABEL_DESCRIPTION,
        },
        allowed_statuses=(201, 422),
    )
    return created.status == 201


def _issue_matches_sha(issue: dict[str, Any], sha: str) -> bool:
    """Match ONLY a dedicated `Commit:` line in the issue body, not incidental prose mentions."""
    body = issue.get("body") or ""
    if not isinstance(body, str) or not sha:
        return False
    pattern = re.compile(rf"(?mi)^\s*(?:-\s*)?Commit:\s*`?{re.escape(sha)}`?\s*$")
    return bool(pattern.search(body))


def find_open_issue_for_sha(
    client: GitHubClient,
    *,
    repo: str,
    sha: str,
    label: str,
) -> dict[str, Any] | None:
    """Return an open non-PR issue with `label` whose Commit field matches `sha`, if any."""
    query = urllib.parse.urlencode({"state": "open", "labels": label, "per_page": 100})
    issues_path = f"/repos/{repo}/issues?{query}"
    for item in client.iter_paginated(issues_path):
        if "pull_request" in item:
            continue
        if _issue_matches_sha(item, sha):
            return item
    return None


def _format_jobs_markdown(failed_jobs: dict[str, str]) -> str:
    if not failed_jobs:
        return "- (no job states reported)"
    return "\n".join(f"- `{name}`: {state}" for name, state in sorted(failed_jobs.items()))


def report_main_failure(
    client: GitHubClient,
    *,
    repo: str,
    sha: str,
    workflow: str,
    run_url: str,
    failed_jobs: dict[str, str],
    label: str = DEFAULT_LABEL,
) -> dict[str, Any]:
    """Open a `nightly`-labelled issue or comment on the existing open issue for `sha`."""
    label_created = ensure_label(client, repo=repo, label=label)
    existing = find_open_issue_for_sha(client, repo=repo, sha=sha, label=label)
    jobs_md = _format_jobs_markdown(failed_jobs)

    if existing is not None:
        number = existing["number"]
        comment_body = (
            f"Additional non-passing `main` run for commit `{sha}`.\n\n"
            f"- Workflow: `{workflow}`\n"
            f"- Commit: `{sha}`\n"
            f"- Run: {run_url}\n\n"
            f"### Non-passing jobs\n"
            f"{jobs_md}\n"
        )
        resp = client.request(
            "POST",
            f"/repos/{repo}/issues/{number}/comments",
            payload={"body": comment_body},
            allowed_statuses=(201,),
        )
        comment = resp.json() or {}
        if not isinstance(comment, dict):
            raise GitHubAPIError(f"Expected object from comment create, got {type(comment).__name__}")
        return {
            "action": "commented",
            "label": label,
            "label_created": label_created,
            "issue_number": number,
            "issue_url": existing.get("html_url"),
            "comment_url": comment.get("html_url"),
        }

    short_sha = sha[:7]
    title = f"main failure ({workflow}): {short_sha}"
    issue_body = (
        f"A `main` check run did not pass.\n\n"
        f"- Workflow: `{workflow}`\n"
        f"- Commit: {sha}\n"
        f"- Run: {run_url}\n\n"
        f"### Non-passing jobs\n"
        f"{jobs_md}\n"
    )
    resp = client.request(
        "POST",
        f"/repos/{repo}/issues",
        payload={"title": title, "body": issue_body, "labels": [label]},
        allowed_statuses=(201,),
    )
    created_issue = resp.json() or {}
    if not isinstance(created_issue, dict):
        raise GitHubAPIError(f"Expected object from issue create, got {type(created_issue).__name__}")
    return {
        "action": "created",
        "label": label,
        "label_created": label_created,
        "issue_number": created_issue.get("number"),
        "issue_url": created_issue.get("html_url"),
        "comment_url": None,
    }


def write_github_output(output_path: str | Path | None, key: str, value: str) -> None:
    if not output_path:
        return
    with Path(output_path).open("a", encoding="utf-8") as handle:
        handle.write(f"{key}={value}\n")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    subparsers = parser.add_subparsers(dest="command", required=True)

    sr = subparsers.add_parser("should-run", help="Decide whether nightly full suite must run")
    sr.add_argument("--repo", required=True, help="owner/repo")
    sr.add_argument("--workflow", required=True, help="workflow filename or id")
    sr.add_argument("--branch", default="main", help="target branch (default: main)")
    sr.add_argument("--head-sha", required=True, help="current HEAD SHA")
    sr.add_argument("--event", required=True, help="GitHub event name (schedule or workflow_dispatch)")
    sr.add_argument("--current-run-id", default=None, help="current workflow run id to exclude")
    sr.add_argument("--job-name", default=DEFAULT_FULL_SUITE_JOB, help="full-suite job name")
    sr.add_argument("--check-job-name", default=DEFAULT_CHECK_JOB, help="decision job name")
    sr.add_argument("--api-base", default=os.environ.get("GITHUB_API_URL", DEFAULT_API_BASE))
    sr.add_argument("--token", default=None, help="GitHub token (defaults to GITHUB_TOKEN)")
    sr.add_argument("--github-output", default=None, help="output file (defaults to GITHUB_OUTPUT)")

    rf = subparsers.add_parser("report-failure", help="Open or update nightly issue on main failure")
    rf.add_argument("--repo", required=True, help="owner/repo")
    rf.add_argument("--sha", required=True, help="full commit SHA")
    rf.add_argument("--workflow", required=True, help="workflow name")
    rf.add_argument("--run-url", required=True, help="workflow run URL")
    rf.add_argument("--failed-jobs", default=None, help="JSON needs object or job=state,...")
    rf.add_argument("--run-id", default=None, help="workflow run id to inspect for non-passing jobs")
    rf.add_argument("--run-conclusion", default=None, help="workflow run conclusion fallback")
    rf.add_argument("--label", default=DEFAULT_LABEL, help="issue label (default: nightly)")
    rf.add_argument("--api-base", default=os.environ.get("GITHUB_API_URL", DEFAULT_API_BASE))
    rf.add_argument("--token", default=None, help="GitHub token (defaults to GITHUB_TOKEN)")

    args = parser.parse_args(argv)
    token = args.token if args.token is not None else os.environ.get("GITHUB_TOKEN")
    client = GitHubClient(token=token, api_base=args.api_base)

    if args.command == "should-run":
        decision = should_run_nightly(
            client,
            repo=args.repo,
            workflow=args.workflow,
            branch=args.branch,
            head_sha=args.head_sha,
            event=args.event,
            current_run_id=args.current_run_id,
            job_name=args.job_name,
            check_job_name=args.check_job_name,
        )
        output_path = args.github_output if args.github_output is not None else os.environ.get("GITHUB_OUTPUT")
        write_github_output(output_path, "run", "true" if decision["run"] else "false")
        print(json.dumps(decision, indent=2, sort_keys=True))
        return 0

    if args.command == "report-failure":
        if args.failed_jobs is not None:
            failed_jobs = parse_failed_jobs(args.failed_jobs)
        elif args.run_id is not None:
            failed_jobs = fetch_non_passing_jobs(
                client,
                repo=args.repo,
                run_id=args.run_id,
                run_conclusion=args.run_conclusion,
            )
        else:
            failed_jobs = {"workflow_run": str(args.run_conclusion or "non-success")}

        result = report_main_failure(
            client,
            repo=args.repo,
            sha=args.sha,
            workflow=args.workflow,
            run_url=args.run_url,
            failed_jobs=failed_jobs,
            label=args.label,
        )
        print(json.dumps(result, indent=2, sort_keys=True))
        return 0

    return 2


if __name__ == "__main__":
    raise SystemExit(main())
