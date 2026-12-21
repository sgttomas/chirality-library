#!/usr/bin/env python3
"""Run the tools/ pytest suites affected by a change set.

Selection is delegated to the ratified selector
(tools/software_workflow/select_affected_checks.py) driven by the routing
profile tools/tools-test-routing.json: suites run when their inputs change;
unknown inputs anywhere select all tool suites. The selection JSON reports
matched paths and identifies repository checks for separate execution.

Change set = committed diff against --base (three-dot merge-base diff)
plus working-tree changes (staged, unstaged, untracked). If the base ref
cannot be resolved the script falls back to running everything — routing
must fail open, never silently skip.

Usage:
  python3 tools/run_affected_tests.py                 # vs origin/main
  python3 tools/run_affected_tests.py --base <ref>    # vs another ref
  python3 tools/run_affected_tests.py --all           # all tools/ pytest suites
  python3 tools/run_affected_tests.py --dry-run       # selection only
  python3 tools/run_affected_tests.py --paths P [P..] # explicit change set
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from importlib.util import find_spec
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
PROFILE = REPO_ROOT / "tools" / "tools-test-routing.json"
SELECTOR = REPO_ROOT / "tools" / "software_workflow" / "select_affected_checks.py"
REPOSITORY_COMMANDS = {
    "deliverables": ("python3 -m tools.deliverables --project . check",),
    "instructions": (
        "python3 tools/validation/validate_agent_instructions.py --json",
        "python3 tools/validation/validate_skill_metadata.py --json",
    ),
}
DATA_APP_NOTE = ("Run data-app design mutations separately with "
                 "python3 -I skills/data-app-spec/tools/test_check_design.py")


def _git(*args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(REPO_ROOT), *args],
        capture_output=True, text=True, check=True,
    ).stdout


def changed_paths(base: str) -> list[str] | None:
    """Committed + working-tree changed paths, or None if base is unusable."""
    try:
        # --no-renames: both halves of a rename select their suites, and Git
        # never reads deleted content for similarity (a blob-less CI clone
        # would otherwise download it, e.g. after a run-record archive).
        committed = _git("diff", "--name-only", "--no-renames", "-z", f"{base}...HEAD", "--")
    except subprocess.CalledProcessError:
        return None
    paths = set(filter(None, committed.split('\0')))
    paths.update(filter(None, _git('diff', '--name-only', '--no-renames', '-z', 'HEAD', '--').split('\0')))
    paths.update(filter(None, _git('ls-files', '--others', '--exclude-standard', '-z').split('\0')))
    return sorted(paths)


def load_profile() -> dict:
    return json.loads(PROFILE.read_text(encoding="utf-8"))


def select_checks(paths: list[str]) -> dict:
    profile = load_profile()
    if not paths:
        return {
            "schema": "chirality-affected-checks/v1",
            "paths": [],
            "checks": sorted(profile["always_checks"]),
            "repository_checks": [],
            "unmatched_paths": [],
            "reasons": {},
        }
    result = subprocess.run(
        [sys.executable, str(SELECTOR), str(PROFILE), "--paths-json-stdin"],
        input=json.dumps(paths), capture_output=True, text=True, check=True,
    )
    selected = json.loads(result.stdout)
    unknown = selected['unmatched_paths']
    if unknown:
        selected['checks'] = sorted(profile['checks'])
        selected['repository_checks'] = ['deliverables', 'instructions']
        selected['reasons']['unknown-inputs'] = unknown
    return selected


def full_selection(reason: str, paths: list[str]) -> dict:
    return {"checks": sorted(load_profile()["checks"]),
            "repository_checks": ["deliverables", "instructions"],
            "unmatched_paths": [], "reasons": {"*": [reason]}, "paths": paths}


def workflow_outputs(selection: dict) -> dict[str, bool]:
    checks = selection['checks']
    return {"has_tests": bool(pytest_dirs(checks)),
            "instructions": 'instructions' in selection['repository_checks'],
            "deliverables": 'deliverables' in selection['repository_checks'],
            "needs_zsh": 'scaffolding' in checks,
            "manual": 'publication' in checks}


def pytest_dirs(check_ids: list[str]) -> list[str]:
    checks = load_profile()["checks"]
    dirs: list[str] = []
    for check_id in check_ids:
        dirs.extend(checks[check_id]["pytest_paths"])
    return sorted(set(dirs))


def run_pytest(dirs: list[str]) -> int:
    if not dirs:
        print('[run-affected] no pytest suites selected', flush=True)
        return 0
    cmd = [sys.executable, "-m", "pytest", "-q"]
    if find_spec("xdist") is not None:
        cmd += ["-n", "auto", "--dist", "loadscope"]
    cmd += dirs
    print(f"[run-affected] {' '.join(cmd)}", flush=True)
    return subprocess.run(cmd, cwd=REPO_ROOT).returncode


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0], epilog=DATA_APP_NOTE)
    parser.add_argument("--base", default="origin/main",
                        help="ref to diff against (default: origin/main)")
    parser.add_argument("--all", action="store_true",
                        help="run every pytest suite under tools/")
    parser.add_argument("--dry-run", action="store_true",
                        help="print the selection and exit without running")
    parser.add_argument("--paths", nargs="+", default=None,
                        help="explicit changed-path list (overrides git)")
    args = parser.parse_args()

    if args.all:
        selection = full_selection('--all', ['--all'])
    else:
        paths = args.paths if args.paths is not None else changed_paths(args.base)
        if paths is None:
            print(f"[run-affected] base {args.base!r} not resolvable; "
                  "selecting all tool suites", flush=True)
            selection = full_selection('base-unresolvable', [])
        else:
            selection = select_checks(paths)

    print(json.dumps(selection, indent=2, sort_keys=True), flush=True)
    dirs = pytest_dirs(selection["checks"])
    skipped = sorted(set(load_profile()["checks"]) - set(selection["checks"]))
    print(f"[run-affected] selected {len(selection['checks'])} pytest suite(s), "
          f"skipping {len(skipped)}: {', '.join(skipped) or '(none)'}", flush=True)
    if selection["repository_checks"]:
        print("[run-affected] repository checks are listed only", flush=True)
        for check in selection["repository_checks"]:
            for command in REPOSITORY_COMMANDS[check]:
                print(f"[run-affected] {command}", flush=True)
    if not skipped or any(
        path.startswith("skills/data-app-spec/") or path == "tools/validation/test_freeze_candidate.py"
        for path in selection["paths"]
    ):
        print(f"[run-affected] {DATA_APP_NOTE}", flush=True)
    if os.getenv('GITHUB_OUTPUT'):
        with open(os.environ['GITHUB_OUTPUT'], 'a') as output:
            for key, enabled in workflow_outputs(selection).items():
                output.write(f"{key}={str(enabled).lower()}\n")
    if args.dry_run:
        print("[run-affected] dry run, no suites executed", flush=True)
        return 0
    return run_pytest(dirs)


if __name__ == "__main__":
    raise SystemExit(main())
