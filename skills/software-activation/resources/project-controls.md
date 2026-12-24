---
name: software-project-controls
description: Establish and challenge the protections for a software undertaking using Chirality project conventions.
metadata:
  kind: instruction
  surface: reference
---
# Software project controls

Apply the following with the project’s adopted rules, approved scope and
actual grants. Preserve existing obligations until the owner revises them.
For project conventions obtain the linked setup guidance from the same
Library revision. If unavailable, withhold the affected comparison. Use
the [activation entry](../SKILL.md) for an independent repository.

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
Modules) right at `project-setup` closeout to catch contract reversals and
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
  strings) only by explicit path or pattern in the check configuration.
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
    Review the stated reason against the structural constraint it claims.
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
- **Purpose of each check.** Require a one-line warrant naming the criterion,
  Interface invariant, boundary rule or fixed defect protected by each required
  step. Fail a missing warrant mechanically. Where no warrant exists, seek
  removal under the project's authority. A purpose alone does not justify the
  continuing cost.
- **Flipped testing pyramid (two test layers only).**
  - *No traditional mocked unit tests:* Do not write tests for internal helpers
    or mock-heavy tests coupled to implementation details, and never add tests
    merely to raise line coverage. Apply this rule immediately to all new pull
    requests.
  - *Two automated test layers only:* Concentrate testing on (1) **end-to-end
    (E2E) tests** along real user, caller or system paths (real binaries, real
    Git/DB/UI flows) and (2) **integration tests for core domain contracts** —
    Interface `MustHold` invariants, known-answer engineering or numerical
    checks (where a wrong answer would not crash), and irreversible safety or
    segregation boundaries.
  - *Prune existing unit tests deliberately, not blindly:* In existing suites,
    remove brittle or internal unit tests only after checking that every domain
    contract or safety boundary they covered is held by an E2E or contract
    integration test.
- **Evidence of behaviour.** Exercise the thin end-to-end path from the
  decomposition as a real caller and tie its outputs to the exact head.
  Challenge checks with a plausible wrong result as above. Include the
  decisive comparison for any consequential claim before relying on it.
  Review changes to fixtures, suppressions, exclusions and expected values
  against independent grounds.
- **Coverage for review.** Where available, compiler or runtime tools may
  report uncovered changed product lines and branches to the reviewer as a
  diagnostic signal of which behaviour could escape examination. Identify
  unmapped changes, unavailable measurements and limits. Coverage is strictly
  advisory — never a gate, never a target and never a reason to add mocked or
  internal unit tests. Missing required E2E or contract evidence blocks even
  with complete line coverage.
- **Targeted mutation.** Authors and reviewers can use an existing tool to
  challenge a consequential or disputed test. Do not build a mutation engine
  during setup or require routine mutation on pull requests or main. An
  owner may require a bounded run for a named risk if a representative trial
  finds consequential gaps cheaper checks miss, equivalent mutations and
  timeouts can be distinguished from real misses, and repeat cost fits the
  budget. Compare continued use with keeping a direct regression test.

## Rule-holder hierarchy and verification ladder

Judgment shapes the purpose, the choice of protection and the evidence
worth obtaining from the outset. This ordering concerns where a specific
property can be upheld. It does not rank the importance of human judgment.

For every acceptance criterion, Interface `MustHold`, and fixed defect, hold
the claim at the strongest layer that pays for its cost, keeping verification
proportional to risk (prefer direct deterministic assertions, invariants, and
targeted comparisons over bloated prose attestations or redundant numeric
dumps):

1. **Code structure:** types, constructors, handles, visibility, and generated
   cross-boundary bindings that make illegal states unrepresentable.
2. **Deterministic and adversarial checks:** fast guardrails (types, strict
   lints, comment controls, boundary check, codegen zero-drift, safety scans);
   **integration tests for core domain contracts** (Interface `MustHold`
   invariants, known-answer engineering/numerical checks, and irreversible
   safety or segregation boundaries); **end-to-end (E2E) tests** along real
   user, caller or system paths; challenges using plausible wrong results;
   and, where invariants warrant them, **property-based testing, fuzzing,
   deterministic simulation, explicit statechart models** for stateful flows,
   differential checks against references, and **formal verification** (such as
   `Kani` or `TLA+`). Omit mock-heavy or internal-helper unit tests coupled to
   implementation details.
3. **Runner-produced empirical evidence:** thin-path or real-caller E2E
   execution artifacts tied to the head commit, paired with safe rollout
   controls (feature flags or staged rollout for shipped UI/application
   features where applicable) and real-time `main`-branch failure alerts.
4. **Targeted judgment:** reserved for what code, coverage, mutation, and
   formal checks cannot prove — whether checks and statecharts capture what the
   criterion and owner actually intend, Deliverable-level honesty against
   `ScopeOfWork.md`, and non-mechanisable high-consequence comparisons.

## The pull-request gate and diff routing

Select fast checks mechanically from the diff, product structure and build
graph. Include safety scans, boundary and warrant checks and report the route
on every change. Map shared inputs explicitly, including documentation,
manifests and generated bindings read outside a package. Select conservatively
when uncertain. Use the relevant tests and caller paths for affected code.
Merge pull requests when the required short check and review pass without
merge-queue rebasing; run the full E2E and contract suite on `main` and
nightly, backed by real-time `main`-CI failure alerts to the project's
Agent 0 (such as webhook-triggered alerts). For shipped UI or application
features where incremental exposure reduces risk, pair fast merges with
feature flags or staged rollout.
Follow [project entry](../../project-setup/resources/project-entry.md#local-verification-and-review) for review, evidence,
[main protection](../../project-setup/resources/project-entry.md#protecting-main) and [adoption](../../project-setup/resources/project-entry.md#adopting-revised-verification-rules).
Apply the project's adopted independent review rule. Routing selects checks
only. It cannot introduce an exception.

Set a project time budget for the required path on pull requests and main.
Measure elapsed time along the critical path excluding queue time. Track
runner time, retries, waiting and maintenance separately. Agents may not add
required work outside the budget, even on push or under a nightly schedule.
Keep discretionary slow work exploratory or schedule it for later qualification
where that meets the need. Existing obligations remain due before reliance.

On overrun escalate to the owner. Agent 0 may make one bounded repair within
authority for measured duplication or a concrete defect. Before further
spending, weakening a requirement or a second cost or reliability repair to
the same control within the project's review window (start with 30 days),
present the protected failure, unique findings, costs and cheaper alternatives.
The owner decides whether to narrow, move, replace, retire or fund the control.
Hold any decision still missing required evidence. At phase close reassess
controls with no demonstrated additional protection. A credible challenge
can justify a rare safety control even with no live findings.

### Testing the gate

Exercise the actual protections the project relies on. For each mechanical
claim, pass a clean control, introduce a violation and verify that disabling
the intended protection makes the case escape. Isolate overlapping checks.
Keep regression cases for those protections and run them on relevant
configuration changes and in the full suite. Typical challenges include

- a forbidden dependency or an unowned file
- a shared input whose dependent test the selector omits
- a broken caller path or drift in generated bindings
- a safety, hygiene or warrant violation
- a route that skips a required comparison.

At activation show how a weakened check could accept a plausible wrong
result that the intended check rejects. Where this needs independent
judgment, use [verification-entry scrutiny](../../project-setup/resources/current-project.md) and state
what the automation cannot establish. At completion compare the actual
behaviour with the scope and declared needs.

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
owning project's verification and review requirements.

Early landings in a Module set the pattern later agents copy. Return each
defect repair with the deterministic check — a type or boundary constraint, a
core domain-contract integration test, or a real-caller E2E check, rather than
a mocked internal unit test — that would have caught it.
For a recurring mistake, first consider a design change that prevents it.
Compare a type, lint rule, boundary check or regression test against the
existing protections and budget before adding a control. When revisiting an
existing suite, prune brittle or internal unit tests deliberately rather than
blindly: remove them only after verifying that every domain contract or safety
boundary they covered is held by an E2E or contract integration test.

- Carry each upgrade under its owning Deliverable (the gate/tooling Deliverable
  for checks and linters; the owning Deliverable of the Module's code for
  internal type or structure tightening, following `Allocation` treatments on
  contended Modules).
- State in one line in the pull request description the concrete observed
  problem removed (a mistake seen twice, a review finding, or an anti-pattern a
  later lane would copy), land the hardening as its own bounded pull request
  without weakening existing checks, and add or update the corresponding
  challenge for each new protection. Changes to required hosted checks
  remain an owner act.
- When a brownfield structural move or crate/package split must precede the
  code landing without letting the move pull request edit its own gate logic
  (updating `PRODUCT_STRUCTURE.md` rows in the move pull request changes
  structure), land a transitional pre-cut gate
  pull request first: enforce the check (such as minimum checked-unit count
  or lint floor) across the **union of both roots while in-scope
  units exist under both** (or verify complete relocation before switching,
  never weakening the floor or accepting zero checked units) and include a
  mixed-state regression case covering a partial split. Once the move lands,
  remove the old-path branch in its own follow-up pull request.
