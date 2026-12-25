---
name: slop-audit
description: Periodically audit a repository and recent agent session history for accumulated code entropy, redundant mocked unit tests, dead abstractions, stale workarounds and recurring agent failure modes. Use after rapid multi-PR bursts or when turning repeated mistakes into deterministic checks and evals.
metadata:
  kind: instruction
  surface: skill
---
# Slop audit

Per-PR linters inspect only changed lines. Across dozens of fast agent
pull requests, entropy still accumulates: wrapper layers that forward to
one caller, internal-helper unit tests that mock out the real contract,
duplicated utilities across modules, stale instructions and recurring
agent slips that keep reappearing in review rounds. Use this skill on a
bounded scope (a package, repository or recent PR window) to surface
real maintenance debt and propose targeted, verifiable cleanup.

Do not use this skill to make sweeping stylistic rewrites during an
unrelated feature PR. Under the [role limits](execution.json),
`HELP_HUMAN`, `HELPS_HUMANS` and `WORKING_ITEMS` may scope and execute
cleanup undertakings under the project's authority; `TASK` returns a
read-only audit report or bounded repair patch as assigned.

## Gather the starting inputs

Anchor the audit to a clean revision (`HEAD`) and a concrete window
(such as the last 20–50 merged PRs, recent CI failures or archived
session logs). Check the repository's standing verification rules,
product structure (such as `execution/PRODUCT_STRUCTURE.md`) and flipped
testing pyramid guidance ([project controls](../software-activation/resources/project-controls.md))
before proposing any removal. Keep private session-log excerpts,
credentials and client data out of public PRs, issues or audit summaries.

## Inspect five entropy classes

Work systematically from empirical evidence rather than aesthetic taste:

1. **Mock-heavy or implementation-coupled unit tests:** Find tests that
   mirror private helpers or mock core collaborators without testing a
   real caller path or domain contract. Confirm an active, CI-executed
   E2E or unmocked domain-contract assertion demonstrably exercises each
   protected failure path (not skipped, nightly-only, or itself mocked)
   before proposing deletion (deliberate pruning).
2. **Dead or single-caller abstractions:** Flag unused exports, pass-through
   wrappers, abandoned feature flags, orphan fixtures and duplicate
   helpers that drift apart.
3. **Rule-to-check gaps (history to evals):** Review recent review
   rejections, `main` failures and agent transcripts for mistakes agents
   made more than once. Ask whether a deterministic CI check, structural
   type or blind-trial case can replace a prose rule ([engineer the environment](../engineer-the-environment/SKILL.md)).
4. **Comment, doc and config drift:** Identify outdated architecture docs,
   stale workflow steps lacking warrants, leftover scratch references or
   duplicated instructions diverging from the authoritative source.
5. **Hidden performance or CI drag:** Spot tests, build steps or runner
   fan-out that grew incrementally across PRs until they breach the
   project's time budget.

For example, an audit may find 40 unit tests covering internal helper
signatures alongside an E2E suite covering the public command. Deleting
the helper tests blindly can drop an edge-case refusal check (such as
symlink escape) that the E2E suite never exercised. Trace each invariant
to an active, CI-executed E2E or unmocked domain-contract assertion that
demonstrably exercises the failure path before pruning; add and
negatively verify the missing case first when a gap appears.

## Verify findings and bound the cleanup

Rank findings by ongoing maintenance and risk cost rather than line
count. Separate:

- **Safe mechanical cleanups** (verifiably unused code, redundant tests
  whose invariants are confirmed held, missing deterministic checks).
- **Decisions requiring the owner or Agent 0** (changing accepted scope,
  weakening a check, retiring a public interface or modifying security
  boundaries).

Never remove a test, fixture or constraint solely to shrink diff size or
speed up CI without proving each underlying behavioral invariant remains
enforced (or explicitly documenting that the test checks only private
mock wiring with no behavioral invariant).

## What following this method can still miss

Static reachability misses dynamically loaded entry points, reflection,
external consumer readers and manual operational scripts. Historical
session mining can also overfit to an old model or retired instruction
version. Check consumer references and run the repository's full
verification suite (plus [conduct-independent-review](../conduct-independent-review/SKILL.md))
before merging cleanup PRs. If an audit stops early, preserve the ranked
finding list with exact file paths, evidence and which areas were not
yet scanned.
