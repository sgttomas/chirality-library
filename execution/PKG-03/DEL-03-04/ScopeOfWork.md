---
schema: chirality-deliverable-sow/v1
deliverable_id: DEL-03-04
package_id: PKG-03
decomposition_basis: execution/_Decomposition/PROJECT_DECOMP.md
project_scope_refs: [SOW-0009, SOW-0017, SOW-0024, SOW-0025, SOW-0064, SOW-0067]
package_objective_refs: [OBJ-001, OBJ-002, OBJ-003, OBJ-004, OBJ-005, OBJ-007]
---

# Working checks and disclosure controls

## Purpose and Objective Traceability

A maintainer can tell which checks a change calls for, what actually ran
on the candidate and where a failure needs attention. Public evidence
can show the problem without exposing private material. Removing a tool
must leave the checks used by surviving work operational.

The [decomposition](../../_Decomposition/PROJECT_DECOMP.md#shared-changes)
assigns MOD-08, MOD-09 and MOD-14 here, with IF-14 through IF-16 and
IF-22. The [PRD](../../../docs/PRD.md) connects independent operation
(LIB-03, LIB-09), disclosure and revision safeguards (LIB-10 to LIB-13,
V4) and continuity through withdrawal (LIB-08, V5).

## Deliverable Definition — Ontology

- **OUT-001** — Read-only disclosure and boundary checks with safe findings and regression cases.
- **OUT-002** — Environment dependencies, versioned check profile, selector, local runner and registered command support.
- **OUT-003** — Hosted short and full verification routes and main-branch failure reporting.
- **OUT-004** — Usage guidance and cases showing coverage, failure, recovery and limits.

DEL-03-01 defines the declaration checks and DEL-03-03 the role and
method checks. DEL-05-01 owns publication, rendering and named-reader
comparisons. DEL-03-05 removes dedicated operations. This deliverable
alone integrates changes to `pyproject.toml`, the routing profile,
runner and hosted workflows. The owner decides changes to required
checks, settings and protections.

## Completion and Reliance Basis — Epistemology

- **REQ-001** — Check identified inputs without altering them. Keep credentials, private evidence and consumer data out of public holdings and diagnostics. Use only cleared or constructed examples.
- **AC-001** — The credential and link scan covers added, modified and retyped material between the stated Git revisions, including a whole candidate against the empty tree. Credential findings, escaping links, added conflict markers and executable material under `execution/` fail their applicable checks. Unreadable inputs fail distinctly. Results identify coverage, exclusions and limits without disclosing sensitive content. A clean pattern scan cannot establish permission to publish.
- **REQ-002** — Select local suites from actual changed inputs, including shared inputs, both sides of a rename and working changes. Preserve supported inclusions, exclusions, command registrations and reasons. Select conservatively when coverage is uncertain.
- **AC-002** — Every retained tool suite is reachable and the full route covers them all. An unknown path or unavailable diff selects full local coverage. An empty selection runs no suite. A caller can distinguish a plan, a skip, an executed check, a failure and an unavailable check. A registered command confers no authority to run it.
- **REQ-003** — Preserve the [standing verification rules](../../../AGENTS.md#verification-and-authority). Keep the short hosted check separate from local evidence by use and full runs. Each required check names the rule or defect it holds.
- **AC-003** — On pull requests and pushes to main, `harness` requires all applicable scans and structural, metadata and instruction checks. Code and CI changes also get comment checks, lint and compilation including the renderer. No product test suite runs on a pull request. An unresolvable required scan base or unsuccessful required step prevents a pass.
- **AC-004** — On main, the nightly route runs the validators and full suite unless the latest finished full run passed at the same head. Dispatch runs the full route. A failed, cancelled or timed-out main run of either workflow opens or updates a `nightly` issue identifying the affected revision and run.
- **REQ-004** — Establish dependencies early. Demonstrate that the selector, shared profile and registered commands work independently before DEL-03-05 withdraws standalone repository discovery. Account for verification uses before removing any supplier under Q2.
- **AC-005** — The same surviving inputs reach their intended checks with discovery absent, before and after withdrawal. Compilation of the manual renderer, its pinned dependencies and the manual metadata test survive publication cleanup. The Python environment retains PyYAML and the `data-app` dependency jsonschema for the specification and design checks. Separate scripts remain visible wherever full tool coverage would otherwise be mistaken for their execution.
- **REQ-005** — Explain invocation, inputs, prerequisites, effects, outputs, failure, limits and recovery. Ordinary local use requires no private material, credentials, sibling checkout, application or online service. State Git and hosted dependencies where the operation uses them.
- **AC-006** — A maintainer with the stated access can follow each supported route and identify missing prerequisites, skipped checks and the next safe step. Evidence identifies the candidate and separates content judgment, executable observations and compatibility. Unavailable comparisons stay unverified. At each change affecting a named consumer, exercise its maintained reader or fixtures at an identified revision against the exact candidate. Under DEL-05-01/REQ-002 report the consequences of the v5.0.0 method break. Hold all other unresolved or incompatible changes, including in later releases, for a supported path or coordinated adapter even without a release claim. Continue unaffected work.

## Production and Verification Method — Praxeology

Prefer preventing a recurring error or exercising it directly. Keep
judgment visible where a check observes only a proxy. Compare the
expected checks from the governed rules, retained callers and test
sources with both the selection and the actual run. A profile cannot
establish its own completeness. For high-consequence changes, run focused
regressions and have an independent reviewer repeat the decisive
comparison on the reviewed commit.

- **VER-001** — Executable check of findings, exits, disclosure and unchanged inputs on an identified clean baseline and constructed changes. Exercise `validate_run_record_leaks.py` on changed material and on a whole candidate. Try each prohibited case, a retyped link, excluded binary, absent revision and unread input. Compare files examined with the actual changes. Inspect the declarative boundary separately over tracked execution inputs.
- **VER-002** — Executable check of selected suites, reasons and actual command effects against a separately enumerated set of tests and shared callers. Try isolated, mixed, excluded, renamed, untracked and unknown paths, a missing diff, empty selection and `--all`. Include skill resources, integrity inputs, the selection and comparison tools and the relocated data application checks. Compare dry runs with authorized executions, including failing and timed-out commands, output containment and cleanup.
- **VER-003** — Comparison with a named reference, the standing short check in AGENTS.md and the [verification guide](../../../tools/validation/README.md#change-checks-and-release-checks). Exercise document, code, workflow and mixed changes, an unreadable base and a failed required step. Compare step warrants, commands, actual job results and the aggregate on the exact candidate with the required set.
- **VER-004** — Executable check of scheduling, dispatch and issue handling with controlled event histories, changed heads, reruns, cancellations, timeouts and unavailable history. Compare with identified hosted runs and notifications where available. Simulated events alone leave delivery by the host unverified.
- **VER-005** — Comparison with a named reference, the pre-withdrawal tests and callers in the identified Git tree under Q2, with an executable check of actual coverage. Remove discovery on a copy, exercise selection and the surviving commands, then repeat after the coordinated edit. Compile the renderer, run its metadata test with declared dependencies and exercise the data application checkers including `test_check_design.py` directly. Account for every removed, missing or skipped case.
- **VER-006** — Judgment by an independent maintainer using the guides on the candidate. Exercise local commands without private dependencies and with prerequisites missing in turn. Compare stated and observed effects and recovery. For the standalone comparisons in tools/software_workflow, distinguish empty containers, literal keys and booleans from missing paths, nested keys and numbers. Try empty, matching, changed and incomplete manifests and compare the listed files with the intended inventory. Trace hosted claims to actual runs and affected consumer claims to DEL-05-01's exact reader results, breaks, gaps and applicable holds.

## Governing Values and Decisions — Axiology

Prefer fewer unnecessary runs and fewer manual steps to explain a
failure. Never trade away required coverage, conservative fallback,
privacy or independent scrutiny to shorten a run.

## Output and Evaluation Matrix

| Output | Objective refs | Requirement/claim refs | Acceptance refs | Verification refs | Evidence expectation |
|---|---|---|---|---|---|
| OUT-001 | SOW-0017, SOW-0025, OBJ-002, OBJ-003, OBJ-005 | REQ-001 | AC-001 | VER-001 | Safe diagnostics, covered and skipped inputs, exit reasons and unchanged trees. |
| OUT-002 | SOW-0017, SOW-0064, OBJ-002, OBJ-004 | REQ-002 | AC-002 | VER-002 | Expected checks beside actual selections, invocations, skips and outcomes. |
| OUT-003 | SOW-0017, SOW-0025, OBJ-002, OBJ-003, OBJ-005 | REQ-003 | AC-003 | VER-003 | Candidate-specific job coverage and failure propagation against the standing rules. |
| OUT-003 | SOW-0017, OBJ-002, OBJ-005 | REQ-003 | AC-004 | VER-004 | Event, revision, run decision and issue outcome with simulation limits. |
| OUT-002 | SOW-0064, SOW-0067, OBJ-002, OBJ-004, OBJ-005 | REQ-004 | AC-005 | VER-005 | Before and after results for every retained use, including independently invoked checks. |
| OUT-004 | SOW-0009, SOW-0017, SOW-0024, OBJ-001, OBJ-002, OBJ-005, OBJ-007 | REQ-005 | AC-006 | VER-006 | Documented behaviour beside actual use, unavailable evidence and consumer disposition. |
