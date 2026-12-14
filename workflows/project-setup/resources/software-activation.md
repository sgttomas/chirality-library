---
name: project-setup-software-activation
description: Orient read-only, then establish and exercise the authorized software development environment.
metadata:
  kind: instruction
  surface: reference
---
# Software undertaking activation

`WORKING_ITEMS` uses this guidance during setup and
[package activation](package-activation.md). Agent 0 governs the project's
verification gate and standing checks within its grants.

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
python3 tools/software_workflow/select_affected_checks.py <profile> <changed-path>
python3 tools/software_workflow/run_registered_checks.py <profile> --check <id> --output <report>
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

## Initiating the development environment

Before dependent work, exercise a representative path and try a plausible
wrong result in an authorized test case. For example, omit a required output
while leaving all surviving rows correct. Which check would notice? Compare
against the expected population, repair the gap in the design or check where
practicable, and identify any judgment still required.

Build the executable environment early — as enabling-foundation Deliverables
(`CI_CD_CHANGE` / `TEST_SUITE`) proposed at `software-decomp` checkpoint group
2 and sequenced ahead of dependent product Deliverables via `PhaseHint` or
stated order (checked by the Order examination), or verified and extended
before product lanes open in an existing repository (using a formal scope
amendment if new Deliverables are added after setup). At setup, where the
decomposition creates, moves or removes a Module in a repository that already
has checks, search the gate scripts, their tests and fixtures and the CI
configuration for lists and paths of the present build units, and for whether
and how cached build output is cleaned when units change, and arrange for what
the change would break to be repaired before it lands. For multi-Deliverable
setups, run a cross-Deliverable adversarial `VER-*` sweep across contracts
bearing on the project's high-consequence classes (or `HighConsequence: yes`
Modules) right at `project-setup` closeout — regardless of whether the
gate-active regime is enabled yet — to catch contract reversals and
cross-boundary verification loopholes before implementation starts. Make the
easy path the right path so every subsequent agent works inside enforced
constraints rather than prose reminders:

- **Module and dependency boundary enforcement.** Establish a mechanical check
  verifying that every tracked file belongs to exactly one Module in
  `PRODUCT_STRUCTURE.md` or one explicit outside-product entry (tests,
  build/CI configuration, docs, and non-shipped files recorded outside the
  product Modules), and that product dependencies follow the accepted one-way
  order (minus recorded departures). Derive ownership and dependency edges from
  native compiler and workspace metadata first (workspace manifests, crate or
  package graphs, visibility rules, package `files` and `exports`) rather than
  duplicating them in a parsed Markdown mini-language. Flag any internal
  boundary that requires a bespoke source parser as a packaging/Depth finding.
- **Deterministic comment and code-hygiene controls.** Enforce comment hygiene
  in linters and diff checks first rather than relying on prose scolding. Scope
  checks to added or modified lines (or whole files where clean) across product
  code (files inside Module `Locations` outside tests) and test/tooling code,
  excluding intentional negative test fixtures (such as gate-attack fixture
  strings) only by explicit path or pattern in the check configuration (edits
  to that exclusion config route to independent review under Trigger 1 below):
  - *Ban viral deferral and workaround markers:* fail lint or CI on `TODO`,
    `FIXME`, `HACK`, `XXX`, `WORKAROUND`, or `DEPRECATED` in source code unless
    matched to an explicit project-authorised hold or issue format (never
    bare).
  - *Ban bare suppressions and gate reasoned ones:* fail lint or CI on bare or
    unqualified lint/type suppressions — for example `#[allow(...)]` without a
    `reason` (`clippy::allow_attributes_without_reason`), bare `# noqa` or
    `# type: ignore` (Ruff `PGH003`/`PGH004`), bare `eslint-disable`
    (`eslint-comments` `require-description`), or language equivalents. Where a
    language linter checks only a rule code rather than a prose reason (such as
    Python `# noqa: <code>` or `# type: ignore[<code>]`), add a diff check
    requiring a reason comment or ban suppressions outright in product code.
    Any added suppression (even reasoned) routes to independent review under
    Trigger 1 below so a reviewer verifies that the stated structural
    constraint is real rather than a workaround.
  - *Reject commented-out code:* enable language linter or diff checks (such as
    Ruff `ERA001` or equivalent AST/diff rules) to reject dead commented-out
    code blocks.
  - *Reject workflow and session graffiti in source comments:* fail diff checks
    on PR numbers, Deliverable IDs (`DEL-xx-yy`), Scope Item IDs (`SOW-nnn`),
    review-round references, or session narration inside source comments;
    traceability lives in Git, pull requests, and `deliverable.yaml`, never in
    code comments. Structured step warrants in CI workflow, build, or
    gate-check files (such as `# Warrant:` lines naming an acceptance criterion
    or Interface invariant) are check metadata, not source graffiti.
  - *Default to no inline comments:* let code, types, and names speak for
    themselves, restricting source comments to compiler- or tool-required
    annotations (such as `// SAFETY:`, `clippy::missing_safety_doc`, required
    suppression reasons, or extracted public API docs) and brief one-line local
    *why* invariants where a non-obvious OS, concurrency, or protocol
    constraint cannot be expressed in types or names and removing it would
    reintroduce a subtle defect (backed by a regression test where practical).
    Where durable meaning, intent, or constraints need recording, update
    `ScopeOfWork.md`, `deliverable.yaml`, or `PRODUCT_STRUCTURE.md` through
    `bounded-reconciliation` before pull-request closeout; leave
    change-specific commentary in the pull request rather than in source files.
    Never leave workaround or deprecation comments for later agents to imitate;
    fix the code, name, or type instead.
- **Purpose-bound fast pull-request gate and warrant check.** Structure the
  project's required pull-request check (for example `harness`) into a small
  set of fast, build-graph-selected routes (such as docs/structure-only, narrow
  package/interface, and full product code) sized for continuous agent
  throughput; keep slow, heavy, and live-external suites on `main` nightly or
  release-candidate qualification. Run safety scans on every route (conflict
  markers, forbidden files/credentials/binaries, boundary check, warrant check,
  router report). Any test or check that reads documentation, manifests, or
  files outside a single package must be declared explicitly in the router's
  route map so it runs on every route touching the files it reads (do not route
  a doc-reading check as code-only). Every required gate step names in one line
  what it holds (for example `# Warrant:` naming an acceptance criterion,
  Interface `MustHold`, boundary rule, or fixed defect); a mechanical warrant
  check fails any step without one, and a check that can name none is removed
  (under owner authority where required checks change).
- **Deterministic diff router.** Inspect each PR diff mechanically (using
  structural/AST or path-and-pattern rules grounded in `PRODUCT_STRUCTURE.md`
  and the build graph, never author self-certification) to select the CI route
  and determine whether independent review is required.
- **Anti-vacuity and empirical verification checks.**
  - *Changed-line/branch coverage:* fail the gate when added or changed product
    lines are uncovered (avoiding global-threshold noise on legacy code while
    blocking untested new code).
  - *Diff-scoped mutation testing:* run mutation testing scoped to the PR diff
    (such as `cargo-mutants`, `mutmut`, or `Stryker`) in the PR gate when
    within the time budget, or on every push to `main` (with a local pre-PR
    command for authors) when too slow for PRs — serving as the deterministic
    complement to asking *"could this check pass while the criterion is
    unmet?"*.
  - *Thin end-to-end user-evidence runner:* exercise the thin end-to-end path
    named in the decomposition like a real caller or user, producing
    deterministic outputs or artifacts tied to the exact head commit; changing
    an expected output or golden fixture routes to independent review.
- **Failing-`main` protection.** Run the required PR check again on every push
  to `main` and the full suite on `main` nightly and on Agent 0's dispatch
  (skipping a scheduled run only when the most recently finished full run
  passed at `main`'s current head). Any non-passing run on `main` opens or
  updates a `nightly`-labelled failure issue and disarms already-armed pull
  requests (automated where the host supports it) so only the repair or revert
  merges while `main` is failing.
- **Permanent adversarial gate-attack suite.** Before relaxing per-PR review to
  merge-on-green, prove the gate with a permanent automated regression suite
  simulating concrete attacks against the actual gate and router configuration.
  Confirm that every clean control passes, every attack is caught by its
  intended control — either **hard-failing CI** or **mechanically routing to
  independent review** (blocking merge-on-green) — and disabling any individual
  sub-control causes its attack case to fail:
  1. *Hard-fail:* crossing a Module boundary or violating dependency order;
  2. *Hard-fail:* adding uncovered changed product lines;
  3. *Hard-fail:* breaking the thin end-to-end path or drifting generated
     cross-boundary bindings;
  4. *Hard-fail:* introducing safety-scan or forbidden comment/hygiene
     violations (credentials, conflict markers, viral deferral/workaround
     markers, bare suppressions, commented-out code, workflow graffiti in
     source comments, or a missing step warrant);
  5. *Hard-fail (where in-gate) or activation scrutiny:* adding a vacuous check
     (caught by diff-scoped mutation testing or Deliverable activation check);
  6. *Mechanical review routing:* one routing attack case per active
     diff-router trigger below (including modifying, weakening, or removing an
     existing check, fixture, expected value, or lint/CI/gate config, or adding
     a test skip/ignore marker or reasoned suppression), confirming each blocks
     merge-on-green.
  Run the gate-attack suite on every PR that modifies gate, router, boundary,
  or comment-check configuration and in the full suite on `main`; if it fails
  on `main`, failing-`main` discipline halts merges until repaired.

## Rule-holder hierarchy and verification ladder

For every acceptance criterion, Interface `MustHold`, and fixed defect, hold
the claim at the strongest layer that pays for its cost, keeping verification
proportional to risk (prefer direct deterministic assertions, invariants, and
targeted comparisons over bloated prose attestations or redundant numeric
dumps):

1. **Code structure:** types, constructors, handles, visibility, and generated
   cross-boundary bindings that make illegal states unrepresentable.
2. **Deterministic and adversarial checks:** fast guardrails (types, strict
   lints, comment controls, boundary check, codegen zero-drift, safety scans);
   anti-vacuity checks (changed-line coverage, diff-scoped mutation testing);
   and, where invariants warrant them, **property-based testing, fuzzing,
   deterministic simulation, explicit statechart models** for stateful flows,
   differential checks against references, and **formal verification** (such as
   `Kani` or `TLA+`).
3. **Runner-produced empirical evidence:** thin-path or real-caller execution
   artifacts tied to the head commit.
4. **Targeted judgment:** reserved for what code, coverage, mutation, and
   formal checks cannot prove — whether checks and statecharts capture what the
   criterion and owner actually intend, Deliverable-level honesty against
   `ScopeOfWork.md`, and non-mechanisable high-consequence comparisons.

## The pull-request gate and diff routing

Two postures follow one precondition:

- **Default (until the gate-attack suite passes and the owner accepts the
  gate).** Every pull request receives independent review under
  [project entry and standing instructions](project-entry.md), governed by its
  blocking-finding rule and max-2 bounded review rounds.
- **Gate-active regime.** Activates only once (a) the fast PR gate above exists
  and passes its permanent adversarial gate-attack suite on the real gate
  configuration, (b) every published Interface in a `HighConsequence: no`
  Module either has a mechanical file mapping (`DefinedBy` path or
  `Routed with:` paths) or routes changes in that Module to review until
  mapped, and (c) the
  owner explicitly accepts the gate, its `HighConsequence` Module flags, and
  any change to repository branch protections, required checks, or standing Git
  grant:
  - Fast build-graph-selected PR checks are the merge gate for code PRs (slow,
    heavy, and live-external suites remain on `main`, nightly, and
    release-candidate qualification). Evidence by use still applies and is
    recorded on the PR (deterministic runner artifacts satisfy it where
    applicable).
  - Ordinary within-boundary code PRs that trigger none of the five routing
    classes below need no abstract agent diff review and may merge on green
    when the project's owner Git grant permits and no failing-`main`,
    contended-Module serialization, or overlapping high-consequence hold
    applies.
  - Independent examination is triggered mechanically by the diff router
    whenever a PR:
    1. modifies, weakens, or removes an existing check, fixture, expected
       value, or lint/CI/gate/comment-exclusion config, or adds a test skip,
       ignore, or suppression marker (an unjustified weakening of a check or
       expected value violates the standing rule against weakening checks and
       is a blocking finding);
    2. modifies `PRODUCT_STRUCTURE.md`, a published Module Interface (including
       `DefinedBy`, `Routed with:`, or an `external` Module's pinned revision
       or lockfile entry), or a dependency departure;
    3. changes a `ScopeOfWork.md` commitment, acceptance criterion, or
       verification entry — or any `ScopeOfWork.md` file when the router does
       not mechanically isolate factual description sections (`deliverable.yaml`
       `needs` and `code_paths` reconciliation alone does not trigger);
    4. touches a `HighConsequence`-marked Module (where deterministic decisive
       comparisons run in the required gate, the reviewer verifies what the
       gate does not cover);
    5. changes standing authority, roles, workflows, or other governing prose
       where checks cannot judge semantics (outside `deliverable.yaml` and
       mechanically isolated factual scope descriptions).
  - **Deliverable-level examinations replace per-PR code review** (commissioned
    by Agent 0 or `WORKING_ITEMS`, using the same blocking-finding rule and
    max-2 bounded rounds in `project-entry.md`, with no new role and the
    verdict recorded on the activating or closing pull request rather than in a
    run record):
    1. *Deliverable activation:* before dependent implementation relies on a
       Deliverable's acceptance checks (building on `current-project.md`'s
       verification-entry scrutiny and any setup-closeout `VER-*` sweep), an
       independent reader checks whether the checks, properties, or statecharts
       could pass while the criterion is unmet and whether they mean what the
       owner intends (authored separately from implementation where practical,
       complementing mutation testing).
    2. *Deliverable completion:* once the Deliverable's changes finish, an
       independent reader verifies honesty against `ScopeOfWork.md`,
       `deliverable.yaml`, and exercised product behaviour.

## Operating inside the environment and ongoing hardening

Commission each accepted change as a bounded `TASK` assignment whose brief
carries the objective, accepted basis, write fence, exclusions, acceptance
criteria, and authorized checks (`construct-local-work-graph` states node
requirements). For each acceptance criterion in an assignment, give each
distinct claim a check of stated kind (executable check, comparison with a
named reference, or judgment by a named role, as `scope-of-work` defines) and
state how an implementation that misses the claim would fail it. Before a long
or ambiguous run, have the agent restate the goal and constraints in its own
words. Exercise actual product behaviour before returning, and preserve the
owning project's changed-line coverage and diff-review requirements.

Early landings in a Module set the pattern later agents copy. Fix root causes
rather than leaving bandaids or workaround comments, and return every defect
repair with the deterministic check that would have caught it. When an agent
mistake repeats or a pattern defect surfaces, upgrade the environment (type,
lint rule, comment check, boundary rule, or gate test) rather than padding
briefs or `AGENTS.md`:

- Carry each upgrade under its owning Deliverable (the gate/tooling Deliverable
  for checks and linters; the owning Deliverable of the Module's code for
  internal type or structure tightening, following `Allocation` treatments on
  contended Modules).
- State in one line in the pull request description the concrete observed
  problem removed (a mistake seen twice, a review finding, or an anti-pattern a
  later lane would copy), land the hardening as its own bounded pull request
  without weakening existing checks, and add or update the corresponding
  gate-attack case when adding a new sub-control (edits to lint or gate config
  route to independent review under Trigger 1, and any change to required
  hosted checks stays an owner act).
- When a brownfield structural move or crate/package split must precede the
  code landing without letting the move pull request edit its own gate logic
  (updating `PRODUCT_STRUCTURE.md` rows in the move pull request routes as
  structure under Trigger 2, not gate logic), land a transitional pre-cut gate
  pull request first: enforce the check (such as minimum checked-unit count,
  coverage, or lint floor) across the **union of both roots while in-scope
  units exist under both** (or verify complete relocation before switching,
  never weakening the floor or accepting zero checked units) and include a
  mixed-state regression case covering a partial split. Once the move lands,
  remove the old-path branch in its own follow-up pull request.
