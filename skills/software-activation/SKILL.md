---
name: software-activation
description: Establish, inspect or repair a software development environment. Trace what a change reaches and challenge the protections before people or agents depend on them.
metadata:
  kind: instruction
  surface: skill
---
# Activate a software development environment

Start with a change someone needs to make and a result they must be
able to rely on. Use this directly on an existing repository or a new
undertaking. No prior project setup, decomposition or Library profile
is required. A request for orientation alone ends after the first section.

[WORKING_ITEMS](execution.json) leads within its assignment. TASK can
return a bounded orientation by brief without selecting this skill.
The project governs access, budgets and review. Agent 0 acts within its
grants. The owner decides changes to required checks, protections and
risk acceptance. This method grants no permission to execute anything.

## Read-only orientation

For unfamiliar software, start with the objective, accepted basis, project
instructions and permitted read scope. A bounded TASK can return this
orientation alone. Use targeted file listing, search and reading within
that boundary. Do not execute discovered code or commands, install packages,
contact services, generate files or modify the project.

Trace the relevant manifests and entry points through the modules, interfaces
and dependencies to the affected output. Locate its owners, generated and
maintained sources, and the tests and build, lint, type and CI configuration
that cover it. Inspect a project profile only where adopted. Cite observed
paths and distinguish registered commands from examples. Return supported
inferences separately, including likely effects and suggested work boundaries.
Identify missing evidence, inaccessible sources and outstanding choices.
An observed command confers no permission to run it.

## Authorized check selection and execution

Proceed only under authority covering the commands and their effects. Use
the repository's own configuration and prerequisites. Where the project
adopts `software-workflow.json`, the selected Library supplies these Python 3
commands, run from its root with the project's actual profile and paths.

```sh
python3 -B tools/software_workflow/select_affected_checks.py <profile> <changed-path>
python3 -B tools/software_workflow/run_registered_checks.py <profile> --check <id> --output <report>
```

Pass all changed paths as separate arguments to the first command. It
prints a plan. Inspect unmatched paths, shared inputs and
repository checks against the change. Use the project's conservative fallback
when selection is uncertain. For an empty selection skip execution. The second
command **runs** the registered commands and writes a report within the profile's
workspace. Repeat `--check` for each authorized ID. Omitting it selects every
registered check. Inspect commands, dependencies, working directories and
the authorized report path first. Compare expected checks with actual
results at the selected revision. Report skips, failures and unavailable
checks separately. After an interruption establish what ran and what changed
before retrying.

## Establish one working path

For a new repository start with the intended caller, the smallest agreed
operation and a result the caller can distinguish from failure. Identify
the runtime, build inputs, versions and authority needed to create that
path. For an existing one, use its real entry point and checks. Where a
shared tool is required, obtain it from the selected Library at the paths
above with Python 3 and its [documented prerequisites](../../tools/REGISTRY.md#software-workflow).
A missing dependency holds the affected operation only.

Choose a working environment that lets the contributor try the changes
they need. A separate checkout can keep edits apart while sharing a
database or build cache. If that matters, isolate the affected resource
or run the work in a sandbox, container or virtual machine. Check where
the build, tests and setup scripts actually run and which resources
they still reach.

Where the team expects to recreate the environment, try a clean start
from the declared inputs within the assignment. Check that the caller
still gets the expected result. Keep irreplaceable inputs and useful
outputs recoverable outside any disposable environment. If a rebuild
or restore was not exercised, say what remains unverified.

For a project using Chirality setup or its verification rules, apply the
[project controls](resources/project-controls.md) before dependent work.
They cover work order, changes to build units, verification across
interfaces, code hygiene, budgets, review and ongoing hardening. Obtain
the companion if missing before claiming those protections are ready.

Within the authorized scope, exercise the path on disposable inputs.
Compare with a reference independent of the code under examination.
Record enough to identify the revision, command, configuration and
observed effect in the project's existing review route.

## Challenge what the next contributor can rely on

* Pick a plausible error that would affect this caller. Which design
  constraint prevents it, which check detects it, and what still needs
  someone's judgment? Prefer the strongest affordable protection.
* Try a valid control and the error. In an isolated copy where permitted,
  disable the intended protection and see whether the error escapes.
  If another check masks the result, isolate the effects or report the
  uncertainty. Never weaken the real gate to conduct a trial.
* Trace a change through the actual test selection. Check that it reaches
  the build and operation in use. Include a shared input and a stale
  output when relevant. An empty result needs an explanation.
* Compare the cost and coverage with existing protections. Repair an
  authorized gap at its source. Preserve a regression case. Where the
  means or authority are missing, identify the exposed work and the
  person who can settle the outstanding choice.

For example, move a calculation to a second module on a test copy.
Break its output deliberately. If a clean run still passes, check whether
the selector missed the new module or the caller used a cached result.
A test failing on the old module alone would miss the same defect.
Try a clean build and the normal incremental build.

Return what can proceed, the checks and paths actually exercised,
unexamined claims and the limits on relying on them. Distinguish a
working check from fitness of the product. Revisit the arrangement
when a new entry point or recurring error challenges its coverage.
