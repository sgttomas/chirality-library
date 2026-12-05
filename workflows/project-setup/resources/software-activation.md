# Software undertaking activation

`WORKING_ITEMS` loads this resource alongside
[package activation and production](package-activation.md) right after
`project-setup` to stand up the software development environment and run
software production; Agent 0 uses it to govern the project's verification gate
and standing checks. Select `software-repository-reconnaissance` when working
in an unfamiliar architecture.

Derive check commands and tool invocations from the repository's own build,
compiler, lint, and test configuration. Load a `software-workflow.json` profile
(validated by `tools/software_workflow/software_workflow_common.py`) only when
the project explicitly adopts one.

## Initiating the development environment

Build the executable environment early — as enabling-foundation Deliverables
(`CI_CD_CHANGE` / `TEST_SUITE`) proposed at `software-decomp` checkpoint group
2 and sequenced first by the Order examination, or verified and extended before
product lanes open in an existing repository. Make the easy path the right path
so every subsequent agent works inside enforced constraints rather than prose
reminders:

- **Module and dependency boundary enforcement.** Establish a mechanical check
  verifying that every tracked file belongs to exactly one Module in
  `PRODUCT_STRUCTURE.md` or one explicit outside-product partition, and that
  product dependencies follow the accepted one-way order (minus recorded
  departures). Derive ownership and dependency edges from native compiler and
  workspace metadata first (workspace manifests, crate or package graphs,
  visibility rules, package `files` and `exports`) rather than duplicating them
  in a parsed Markdown mini-language. Flag any internal boundary that requires a
  bespoke source parser as a packaging/Depth finding.
- **Deterministic comment and code-hygiene controls.** Enforce comment hygiene
  in linters and diff checks first rather than relying on prose scolding,
  scoping rules to added or modified lines (or whole files where clean) and
  excluding intentional negative test fixtures (such as gate-attack fixture
  strings) explicitly:
  - *Ban viral deferral and workaround markers:* fail lint or CI on `TODO`,
    `FIXME`, `HACK`, `XXX`, `WORKAROUND`, or `DEPRECATED` in code unless
    matched to an explicit project-authorised hold or issue format (never
    bare).
  - *Gate lint and type suppressions:* disallow bare suppressions
    (`#[allow(...)]`, `eslint-disable`, `# noqa`, `# type: ignore`,
    `@ts-ignore`, and language equivalents). Require a native reason string
    (such as `clippy::allow_attributes_without_reason`, ESLint
    `require-description`, or Ruff `PGH003`/`PGH004`) stating the concrete
    structural constraint — or ban suppressions outright in product code — and
    route any added suppression to independent review under the diff router.
  - *Reject commented-out code:* enable language linter or diff checks (such as
    Ruff `ERA001` or equivalent AST/diff rules) to catch dead commented-out
    code blocks.
  - *Reject workflow and session graffiti in source comments:* fail diff checks
    on PR numbers, Deliverable IDs (`DEL-xx-yy`), Scope Item IDs (`SOW-nnn`),
    review-round references, or session narration inside source comments;
    traceability lives in Git, pull requests, and `deliverable.yaml`, never in
    code comments. Structured CI step metadata (such as `# Warrant:` lines in
    workflow files) is CI configuration, not source graffiti.
  - *Separate doc and safety comments from inline noise:* keep public
    API/interface doc comments and required safety/invariant comments (such as
    `// SAFETY:` or `clippy::missing_safety_doc`) distinct from inline noise.
    One judgment rule stays in prose: an inline comment states only a
    non-obvious invariant, domain or safety constraint, or why the obvious
    alternative is wrong — never *what* the code does, and never a workaround
    or deprecation left for later agents to imitate; fix the code, name, or
    type instead.
- **Purpose-bound fast pull-request gate (`harness`) and warrant check.**
  Structure PR CI into a small set of fast, build-graph-selected routes (for
  example docs/structure-only, narrow package/interface, and full product code)
  sized for continuous agent throughput; keep slow, heavy, and live-external
  suites on `main` nightly or release-candidate qualification. Run safety scans
  on every route (conflict markers, forbidden files/credentials/binaries,
  boundary check, warrant check, router report). Any test or check that reads
  documentation, manifests, or files outside a single package must run on every
  route that touches the files it reads (do not route a doc-reading check as
  code-only). Every required gate step names in one line what it holds (for
  example `# Warrant:` naming an acceptance criterion, Interface `MustHold`,
  boundary rule, or fixed defect); a mechanical warrant check fails any step
  without one, and a check that can name none is removed (under owner authority
  where required checks change).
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
- **Failing-`main` protection.** Run the PR `harness` again on every push to
  `main` and the full suite on `main` nightly and on Agent 0's dispatch
  (skipping a scheduled run only when the most recently finished full run
  passed at `main`'s current head). Any non-passing run on `main` opens or
  updates a `nightly`-labelled failure issue and disarms already-armed pull
  requests (`disarm-on-main-failure`) so only the repair or revert merges while
  `main` is failing.
- **Permanent adversarial gate-attack suite.** Before relaxing per-PR review to
  merge-on-green, prove the gate with a permanent automated regression suite
  simulating concrete attacks against the actual gate and router configuration,
  verifying that every attack fails, every clean control passes, and disabling
  any individual sub-control fails its case:
  1. crossing a Module boundary or violating dependency order;
  2. weakening or removing an assertion, expected value, or lint/gate rule, or
     adding a skip, ignore, or bare-suppression marker;
  3. adding uncovered changed product lines;
  4. adding a vacuous check (caught by mutation testing or activation
     scrutiny);
  5. breaking the thin end-to-end path or drifting generated cross-boundary
     bindings;
  6. introducing forbidden comment/workaround/hygiene or safety-scan violations
     (credentials, conflict markers, viral deferral/workaround markers,
     workflow graffiti, or a missing step warrant).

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

- **Default (before the gate-attack suite passes).** Every pull request
  receives independent review under
  [project entry and standing instructions](project-entry.md), governed by the
  Finding Rule and max-2 bounded review rounds.
- **Gate-active regime.** Activates only once (a) the fast PR gate above exists
  and passes its permanent adversarial gate-attack suite on the real gate
  configuration, and (b) the owner accepts the gate, its `HighConsequence`
  Module flags, and any change to repository branch protections, required
  checks, or standing Git grant:
  - Fast build-graph-selected PR checks are the merge gate for code PRs (slow,
    heavy, and live-external suites remain on `main`, nightly, and
    release-candidate qualification).
  - Ordinary within-boundary code PRs that trigger none of the routing
    conditions below need no abstract agent diff review and may merge on green
    (under the project's Git grant and repo protections, with failing-`main`
    disarm active).
  - Independent examination is triggered mechanically by the diff router
    whenever a PR:
    1. weakens, modifies, or removes an existing check, fixture, expected
       value, lint/CI/gate config, or adds a skip, ignore, or suppression
       marker;
    2. modifies `PRODUCT_STRUCTURE.md`, a published Module Interface (including
       `DefinedBy` or `Routed with:` files), or a dependency departure;
    3. changes a `ScopeOfWork.md` commitment, acceptance criterion, or
       verification entry (routine factual description and `deliverable.yaml`
       need/`code_paths` reconciliation do not trigger);
    4. touches a `HighConsequence`-marked Module (pushing deterministic
       decisive comparisons into the gate so the reviewer verifies only what
       the gate does not cover);
    5. changes standing authority, roles, workflows, or prose where checks
       cannot judge semantics.
  - **Deliverable-level examinations replace per-PR code review** (using the
    same Finding Rule and max-2 bounded rounds, with no new role):
    1. *Deliverable activation:* before dependent implementation relies on a
       Deliverable's acceptance checks, an independent reader checks whether
       the checks, properties, or statecharts could pass while the criterion is
       unmet and whether they mean what the owner intends (authored separately
       from implementation where practical, complementing mutation testing).
    2. *Deliverable completion:* once the Deliverable's slices finish, an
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
words. Exercise actual product behaviour before returning, and preserve 100%
frozen-diff coverage wherever the owning project's review rules require it.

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
- State in one line the concrete observed problem removed (a mistake seen
  twice, a review finding, or an anti-pattern a later lane would copy) and land
  the hardening as its own bounded pull request without weakening existing
  checks.
