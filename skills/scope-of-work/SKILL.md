---
name: scope-of-work
description: Initialize, convert, revise under an accepted scope-change amendment, validate, and independently verify one objective-anchored PROJECT/SOFTWARE ScopeOfWork.md under the active SOW_V1 transition contract. Do not use for DOMAIN/KTY or independent schemas, lifecycle changes, or unauthorized corpus conversion.
metadata:
  kind: instruction
  surface: skill
---

# Write or verify a deliverable scope

## What a scope says

A scope gives its deliverable an identity and the criteria to achieve. It is
the local objective the code is measured against, not a description of the
code. Each part says what is intended, under what conditions and what
would establish adequacy. In frontmatter use `schema: chirality-deliverable-sow/v1`,
the accepted numeric `deliverable_id` and `package_id`, the
`decomposition_basis` path and the accepted `project_scope_refs` and
`package_objective_refs` as inline lists. Keep comments on separate lines.
Use these six level-two headings in order.

1. **Purpose and Objective Traceability** — Describe the contribution in
   words and link it to its decomposition and PRD objective. Where applicable,
   state the release target it serves.
2. **Deliverable Definition — Ontology** — Identify the outputs, terms and
   boundaries that define the product.
3. **Completion and Reliance Basis — Epistemology** — State requirements
   and acceptance criteria as observable properties of the product.
4. **Production and Verification Method — Praxeology** — Explain method
   choices that define the product and how each criterion is examined.
5. **Governing Values and Decisions — Axiology** — State the values that
   govern trade-offs. In one or two sentences, name the measure to improve
   and what it may never trade away. Criteria are additive. Where relevant,
   prefer less code, deletion and native tooling to reduce reader effort
   while preserving criteria and `MustHold` invariants. For refactoring,
   identify the simplification or reduction in reader effort that justifies
   the change. A new capability enters through scope change.
6. **Output and Evaluation Matrix** — Trace each output through its criteria
   to the evidence needed. Use these columns in order.

```markdown
| Output | Objective refs | Requirement/claim refs | Acceptance refs | Verification refs | Evidence expectation |
|---|---|---|---|---|---|
```

Use stable local IDs as in `- **AC-001** — …`. Keep each criterion and each
verification definition on one line so the checklist carries its full text.

**The scope leads.** Objectives and criteria come from the PRD, the
decomposition, the release target and the owner's decisions, never from the
code. A commitment the code has not met stays as written; the shortfall is the
work to do. A description is corrected only where intended behaviour and
boundary are unchanged. Something the code does enters a scope only if an
acceptable replacement implementation would also have to do it and a PRD
clause, the decomposition or an owner decision already authorises it. Changed commitments, unresolved intent and code outside
the deliverable's identity go to the owner.

**Current statements only.** A decision appears only as the current statement
it settles, with no date, quotation, amendment record or history; Git keeps
earlier text. Something undecided is a plain statement in the part it affects,
deleted when resolved. A scope carries no status, progress or "current
implementation" notes, no resolved open items, quoted approvals, repeated
disclaimers or quoted legacy document kits, and no hashes or revision pins of
the project's own mutable files. An exact edition is named only for an external
source such as a published standard.

**Deliverables and lasting invariants.** A deliverable's scope states the why
and the what at the time the work lands; a Module's Interfaces (`MustHold`)
and executable checks carry the lasting what across later changes. When later
work with authority to change that commitment intentionally supersedes behaviour
an earlier criterion stated, amend or retire the earlier criterion in the same
pull request (or through the project's scope-change route where adopted) and
update any required check that names it as what it holds so neither scopes nor
checks rot.

**Requirements and their grounds.** State what the deliverable must achieve and
explain the reasons needed to understand its boundaries and trade-offs. Write
these as current statements, without dates, approval quotations or appeals to
past decisions. Refer to current governing requirements where that clarifies
the relationship; explain a shared reason once.

Each criterion's matrix row identifies the evidence that would establish it and
the comparison or judgment required. Name independent references precisely
enough to examine them. A chosen target is a requirement to assess, not evidence
of its own adequacy. Agreement with the product's earlier output establishes
consistency, not correctness. State any consequential gap in what the evidence
can establish; do not disguise it with a rationale or authority label.

When a criterion covers a population, examine completeness from the governing
scope and sources to the outputs as well as correctness of the outputs present.
Individually correct calculations can omit an in-scope case; every listed
circuit can pass its checks while an in-scope circuit is absent from the list.
Establish the applicable population from evidence independent of the produced
subset, and account for its inclusion, authorized exclusion or unresolved
coverage. A check over existing rows alone cannot establish completeness.

**Changing a statement.** A statement's attribution does not determine who may
change it. Reconcile meaning within the applicable delegation; take changes
outside it to the responsible decision holder. Removing attribution or history
must preserve current obligations, boundaries and action restrictions. If a
requirement appears wrong, explain the problem and proposed correction rather
than changing the objective merely to fit the implementation.

**Independent examination.** A reviewer who did not write the text reads it
without the writer's reasoning, against the PRD, decomposition, neighbouring
scopes and actual work. Trace each criterion to its grounds and examination.
What wrong result could pass? Could a contributor identify a justified next
step and the evidence needed to stop? Report an inadequate examination even
when the format validates. Numerical and runtime claims still need product
checks.

## Purpose

Produce or verify one `SOW_V1` production contract. `MODE=INIT` creates a new
source-grounded PROJECT/SOFTWARE contract; `MODE=CONVERT` preserves every
legacy source range in an isolated `MIGRATION_DUAL` workspace; `MODE=REVISE`
revises an existing `SOW_V1` contract only where an accepted `scope-change`
amendment changes its scope; `MODE=VERIFY` is read-only on production content.

Read [resources/brief.md](resources/brief.md) before accepting a run. Read
[resources/tools.md](resources/tools.md) before invoking tools and use
[resources/checks.md](resources/checks.md) for acceptance.

## Current-project use and reconciliation

A current PROJECT/SOFTWARE locality is ScopeOfWork.md and deliverable.yaml.
`INIT`, `VERIFY` and current-project `REVISE` do not require `_STATUS.md` or a legacy source kit. Preserve
such files if present; their absence is not a reason to create them or invent a
lifecycle state. This skill never advances status.

Ordinary factual reconciliation of an existing contract and its needs occurs
through `bounded-reconciliation` in the implementation PR before integration,
within the project's existing authority. Use these validators to check the
changed contract. Preserve commitments, acceptance criteria and explicit holds;
substantive changes require their actual owner decision. Do not force routine
description corrections into the formal amendment route below. `MODE=REVISE`
remains the route when an accepted scope-change amendment selects it; `CONVERT`
retains its isolated historical source-preservation requirements.

Once the scope exists, the consumer uses
[dependency-extract](../dependency-extract/SKILL.md) for its needs in
`deliverable.yaml`. This is a separate write from scope authoring.

## Roles and command limits

TASK takes one deliverable-local sealed brief and does not delegate.
WORKING_ITEMS and HELPS_HUMANS can also select the skill. Read the
[role and command restrictions](execution.json) with the [tool policy](resources/tools.md#allowed-tools).
Only the listed Python 3 commands within the assigned scope are eligible.
Check those tools under the selected Library's `tools/scope_of_work/`
and the actual host permissions. Report a missing tool or permission and
withhold the affected result.

## Method

1. Confirm `MODE`, exact deliverable path, accepted decomposition basis,
   objective references, format state, and disjoint write targets.
2. [Inspect the format](resources/tools.md#inspect-the-format) before any
   write. `INIT` requires confirmed absence of a contract and of legacy kit
   members. `CONVERT` requires complete `LEGACY_FOUR_DOC` and exact isolated
   migration authority. For `REVISE`, follow
   [revision under an accepted amendment](#revision-under-an-accepted-amendment).
   `VERIFY` reads `SOW_V1` or authorized `MIGRATION_DUAL` without editing.
   Except for confirmed absence under `INIT`, stop before output on missing,
   partial, invalid, ambiguous or unauthorized inputs.
3. For `INIT`, ground every definition in accepted decomposition/source
   evidence. For `CONVERT`, hash the four sources and `_STATUS.md`, then use
   the deterministic converter to create a lossless scaffold. Tests may
   implement verification but never create scope or acceptance criteria.
4. For `INIT` or `CONVERT`, refine the working contract. Define stable IDs,
   complete the matrix, preserve epistemic labels, and mark substantive
   ambiguity `CONFLICT`. When citing an upstream local ID — whether from
   another deliverable (`DEL-NN-NN/REQ-NNN`) or from an upstream PRD or
   specification (`PRD/REQ-NNN`) — use the slash-qualified form or a carve-out
   blockquote (never a space before a bare ID-shaped token such as `PRD
   REQ-NNN`, which scans as an unresolved local reference or silently binds to
   a same-numbered local ID); alternatively omit the ID token and cite by
   document section (`docs/PRD.md §4`, never `PRD §4 (REQ-NNN)`). Inside a
   whole-requirement boundary exclusion checked by
   `check_boundary_owner_resolution.py`, always cite external claims by
   document section rather than `PRD/CLM-NNN`, because its claim matcher reads
   `CLM-NNN` after `/` as a local claim. Under `INIT`, state each verification
   entry's kind (see [Verification entries](#verification-entries)). For
   `CONVERT`, the working contract is the evidence
   candidate and its conversion source markers are never dropped. For `INIT`,
   the working contract is the production `ScopeOfWork.md` itself; there is no
   evidence candidate and no source marker.
5. For `CONVERT` only: run source mapping and parity on the evidence candidate,
   then use the deterministic finalizer to create a separate clean production
   contract and external finalization report. Require the map and parity report
   to bind the clean production hash. `INIT` produces no evidence candidate,
   runs no mapping, parity, or finalization, and authors the production
   contract directly. `REVISE` follows its own steps below and produces no
   evidence candidate.
6. Validate the contract and [derive its exact checklist](resources/tools.md#derive-the-checklist)
   for independent examination. Render HTML only if requested. Under
   `CONVERT` use only the clean finalized contract for these outputs.
7. Return the production contract path and hash, validation result, checklist,
   conflicts, and preservation of `_STATUS.md` if it exists (otherwise report
   that no lifecycle source is used). A separately authorized status act belongs
   to its own actor; this skill never performs it. For `CONVERT`,
   additionally return the evidence-candidate path, source and evidence hashes,
   finalization report, claim map, and parity report. For `REVISE`,
   additionally return the prior contract hash, the amendment reference, the
   revised parts, and the `MODE=VERIFY` result.

## Verification entries

A verification entry that an `INIT` or `REVISE` run writes or changes opens its
one-line definition by stating its kind and what the verification rests on. So
does an entry whose examination an ordinary reconciliation edit changes, in
what it examines or how. A corrected path or name alone does not bring a
stated kind with it. The kinds are:

- **Executable check:** what it observes, which is the behaviour or output the
  criterion names. Where it can observe only a proxy, it says so. The entry
  states the examination whether or not the check exists yet; whether it
  exists is read from the code.
- **Comparison with a named reference:** the reference.
- **Judgment by a named role:** who judges, and what they examine. A
  `HUMAN_REVIEW:` matrix entry is this kind and names the role. A judgment by
  a role that is not a person, such as an independent reviewer agent, is a
  `VER-*` entry.

Choose the kind by what settles pass or fail: a result the check computes and
tests against the criterion, agreement with something external, or someone's
assessment. Automation is incidental. Expected values the criterion itself
determines leave a check executable. An automated test against values
produced elsewhere, such as another solver's output, a prior run or a
published table, is a comparison. An entry that combines kinds states each part. For example:
`Executable check (observes the exported file's rows against the displayed table): …`

Keep the definition on one line, because checklist derivation reads one-line
definitions. A stated kind describes the intended examination. It does not
establish that the check exists, runs or passes.

Entries a run does not change keep their wording. `VERIFY` does not fail an
entry for lacking a stated kind, `REVISE` already leaves everything outside
`REVISION_SCOPE` untouched, and `CONVERT` preserves source meaning and does
not classify.

## Revision under an accepted amendment

`MODE=REVISE` applies to a deferred contract revision only after
[group 3 acceptance](../scope-change/resources/current-project.md#group-3--independently-examined-poststate)
names this deliverable for `MODIFY` or scope-changing `RECLASSIFY`.
[Incremental setup](../project-setup/resources/current-project.md#accepted-scope-amendments)
dispatches the revision. If the amendment itself changed the contract,
verify that result without repeating the edit.

1. Bind the inputs: the accepted amendment and its ID, the accepted
   actions naming this deliverable bound to their reviewed revision/content
   (register hash where that route uses one), the amended
   decomposition basis, the `REVISION_SCOPE` (the parts of the contract the
   amendment changes), and the prior contract's hash.
2. Require the prior hash to match and the contract to validate as `SOW_V1`.
   Check actual authority and holds. `SOURCE_STATE: not used` is valid where
   no lifecycle is adopted. Where a project explicitly requires historical
   state evidence, retain the [brief's restrictions](resources/brief.md#required-fields)
   and refuse missing or unsupported evidence before writing. Existing files
   alone select no lifecycle.
3. Revise only the parts the amendment names: the affected definitions,
   matrix rows and references, and the `decomposition_basis`,
   `project_scope_refs` or `package_objective_refs` values the amendment
   changes. Keep every other byte. Keep existing `OUT-*`, `AC-*`, `VER-*` and
   other local IDs; never renumber them or reuse an ID the amendment removes.
   A verification entry this step writes or changes states its kind (see
   [Verification entries](#verification-entries)).
   Mark a change the amendment does not clearly determine `CONFLICT`.
4. Validate and derive the checklist (Method step 6), then end with a
   `MODE=VERIFY` run on the revised contract. The return includes a diff of
   the prior and revised contracts for the independent check that nothing
   outside `REVISION_SCOPE` changed.

`REVISE` runs only under `NO_STATUS_TOUCH`. After an interruption compare
the actual file with the bound predecessor and the authorized diff. Preserve
partial work and resolve any unexplained mismatch before retrying an edit.

## Non-negotiable constraints

- In `CONVERT`, keep all four legacy documents and `_STATUS.md` byte-identical;
  the isolated dual state remains derivative until atomic replacement by the authorized implementation owner under the
  project's change conventions; the conversion authority and preservation checks
  above still apply.
- Do not modify `_STATUS.md`, lifecycle state, underscore control files,
  historical evidence, or other deliverables.
- Do not run `REVISE` without an accepted amendment that names the
  deliverable, contrary to an adopted lifecycle or actual project hold, or outside the named
  `REVISION_SCOPE`. `REVISE` is not a general editing mode.
- Do not resolve substantive conflicts through formatting.
- Do not treat generated HTML, migration receipts, or parity reports as
  authoritative deliverable truth.
- Do not run `CONVERT` without exact path-scoped migration authority.
- Do not treat `MIGRATION_DUAL` as an accepted deliverable baseline.
- Never integrate the evidence-rich migration candidate. Production must be
  the exact deterministic finalization and contain no migration-only metadata.
- Cite an upstream local ID — from another deliverable or from an upstream PRD
  or specification — by one of exactly two routes, never as a bare ID (if an
  upstream ID need not be named, cite by document section with no ID-shaped
  token, such as `docs/PRD.md §4`). Local-ID syntax is deliverable-scoped: a
  bare `REQ-004` in contract prose always means *this* contract's `REQ-004`, so
  an upstream ID written bare in own-voice prose (including after a space, such
  as `PRD REQ-004`) either collides with a local definition or scans as an
  unresolved local reference. Inside a whole-requirement boundary exclusion
  checked by `check_boundary_owner_resolution.py`, cite external claims by
  document section with no `CLM-NNN` token (because `CLAIM_REF_RE` matches
  `CLM-NNN` even after `/`).
  - **Qualified form (canonical for own-voice prose):** write the upstream
    source or deliverable ID, a `/`, then the local ID — `DEL-01-02/REQ-003` or
    `PRD/REQ-019`. Extraction ignores any ID preceded by `-`, `/`, or a word
    character, so a qualified citation is never harvested as a local definition
    or reference. The hyphen-separated spelling `DEL-01-02-REQ-004` is guarded
    identically, but the slash form is canonical because it parses back into
    its parts unambiguously.
  - **Blockquote form:** quote the upstream text in a `> ` blockquote and add
    an explicit carve-out sentence — "ID-shaped text inside this quotation is
    upstream source context, not a local definition or reference" — naming the
    upstream deliverable in own-voice prose around the quotation. The
    blockquote marker must sit at column 0–3; a blockquote indented four or
    more spaces is not exempt from ID extraction.
- Refuse `ISSUED` preparation unless the brief binds the source commit, all
  four source hashes, `_STATUS.md` hash, and accepted basis. Preparation never
  authorizes integration or reissuance; H1 remains a later human gate.
- Preserve `LEGACY_FOUR_DOC` compatibility; this skill does not retire it.
- Use the derived checklist. Never manually re-extract, summarize, reorder
  or renumber its `AC-*` records.
- For each boundary-exclusion requirement, enumerate the acts it excludes and
  name an owner for each, citing the claim that carries that owner. Enumerating
  the acts in a sentence is semantic work and belongs to this method; the
  resolution half is checked deterministically by
  `check_boundary_owner_resolution.py`, which asserts that every owner ID a
  whole-requirement exclusion names is also named by a claim that requirement
  cites. Where the tool reports `NOT_CHECKABLE` — a per-act exclusion clause
  whose owner is not syntactically bound to a claim — carry the one-for-one
  check in this method instead, and prefer binding the owner to its claim in
  the requirement text so the deterministic check can reach it.
- In the Output and Evaluation Matrix, a row's verification references apply to
  every acceptance criterion in that row. Group acceptance criteria in one row
  only when the row's verification set is exactly the union of those criteria's
  own methods **and those criteria's method sets are identical** — grouping is
  safe only when every criterion in the row is verified by exactly the same
  methods. Otherwise give each acceptance criterion its own row. Union equality
  alone is not sufficient: two criteria with different methods satisfy it while
  each still inherits the other's non-verifying method. Checklist derivation is
  row-scoped and cannot recover a finer pairing.

## Failure semantics

- Return `FAILED_INPUTS` for missing sources, objective mappings, accepted
  basis, required migration authority, lifecycle evidence, or, for `REVISE`,
  an amendment that is not accepted or does not name the deliverable.
- Return `UNSUPPORTED_STATE` for an operation not authorized for the resolved
  format/lifecycle state.
- Return `CONFLICT` for a semantic change or authority question.
- Return `FAILED_VALIDATION` for schema, mapping, parity, or write-boundary
  failures. Preserve evidence and do not claim conversion success.

## Package conversion coordination

For an authorized multi-deliverable representation conversion, WORKING_ITEMS loads [the representation-migration profile](resources/representation-migration.md) to partition batches, dispatch author and independent verifier work, and preserve member-complete evidence. TASK receives one bounded authoring or verification assignment.
