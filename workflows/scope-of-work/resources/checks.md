---
name: scope-of-work-checks
description: Check the selected scope operation and its evidence.
metadata:
  kind: instruction
  surface: reference
---
# QA CHECKS — scope-of-work

Items 2, 5–7, 10–12, 14, and 17 apply to `CONVERT` only; under `INIT` and
`REVISE` they are `NOT_APPLICABLE` and are recorded as such rather than passed
or failed. Items 1, 3, 4, 8, 9, 13, 16, and 18 apply to every mode. Item 15
applies whenever an HTML derivative was requested, in any mode. Items 19, 20,
and 21 apply to every mode. Item 22 applies to `REVISE` only. `VERIFY` runs the
mode-applicable subset read-only. These items check format, mapping and write
boundaries; whether the text is honest is the workflow's independent review.

1. The assignment and accepted source basis cover the deliverable and the proposed
   acts. `CONVERT` additionally has the exact isolated migration authority; current
   `INIT`/`VERIFY` require no historical pilot variance.
2. All four source files exist, remain byte-identical, and retain authority.
3. `_STATUS.md`, if present, is byte-identical and its lifecycle state is unchanged.
   Current `INIT`/`VERIFY`/`REVISE` can have no such source; it remains absent. `CONVERT`
   still requires its selected lifecycle inputs; `REVISE` requires them only
   for an explicitly adopted legacy lifecycle.
4. Working-contract frontmatter, headings, IDs, references, and matrix validate.
5. Every source line is covered by a source marker and disposition.
6. Every marker binds the current source hash and a defined target ID.
7. `MERGED` and `SPLIT` mappings preserve all contributing references.
8. Every `OUT-*` maps to declared scope/objective references.
9. Every `AC-*` maps to `VER-*` or an explicit human-review method. Under
   `INIT` and `REVISE`, each verification entry the run wrote or changed states
   its kind as the workflow's Verification entries section describes
   (`validate_scope_of_work.py --require-verification-kind` checks this for a
   contract `INIT` authored). An unchanged entry that states no kind is not a
   failure in any mode.
10. Finalization is deterministic; its external report binds the evidence
    candidate, clean production hash, source metadata, authority, and any
    `ISSUED` preparation metadata.
11. The clean production contract validates, preserves literal source content
    as quotations, and contains no source markers, migration authority,
    preparation bindings, or migration-candidate labels.
12. The claim map and parity report bind the clean production hash and reject
    a modified or independently authored production file.
13. Deterministic checklist JSON contains every production `AC-*` exactly once,
    in source order, with exact text, qualified/source identity,
    production-contract hash, and its matrix-linked `VER-*` or explicit
    human-review method.
14. Parity passes with no silent drop or text mismatch.
15. Repeated HTML rendering is byte-identical, production-hash-bound, script-free,
    and contains no external resource reference.
16. The return distinguishes schema, project-content, and execution-substrate
    findings.
17. No accepted branch is left in dual-format state, and no evidence-rich
    candidate is selected for integration.
18. Repeated checklist derivation is byte-identical, and invalid or ambiguous
    input without the exact variance fails without an output artifact.
19. Every upstream local ID cited in the contract — whether from another
    deliverable or from an upstream PRD or specification — uses one of the two
    routes in `WORKFLOW.md`: slash-qualified form (`DEL-NN-NN/REQ-NNN`,
    `PRD/REQ-NNN`) or a blockquote carrying an explicit upstream-context
    carve-out (when an upstream ID is omitted, cite by document section with no
    ID-shaped token, such as `docs/PRD.md §4`, never `PRD §4 (REQ-NNN)`). No
    own-voice prose carries a bare ID-shaped token that is not a local
    definition or local reference (for example, `PRD REQ-NNN` with a space
    scans as an unresolved local `REQ-NNN` or silently binds to a same-numbered
    local ID). Inside a whole-requirement boundary exclusion checked by Check
    21, cite external claims by document section with no `CLM-NNN` token so
    `check_boundary_owner_resolution.py` does not scan `/CLM-NNN` as an
    `UNDEFINED_CLAIM`.
20. No Output and Evaluation Matrix row groups multiple `AC-*` whose own
    verification method sets differ — grouping is permitted only when every
    grouped criterion is verified by exactly the same methods, and the row's
    verification set is exactly that shared set; the derived checklist entry
    for each `AC-*` names no method that does not verify it.

21. Every act excluded by a boundary-exclusion requirement resolves one-for-one
    to a named owner in a claim that requirement cites, and
    `check_boundary_owner_resolution.py` reports no `UNRESOLVED_OWNER` or
    `UNDEFINED_CLAIM` finding for the contract. Within a coupled core whose
    members integrate through a joint pull request, scope each member's
    boundary exclusions to that member's own contribution rather than
    forbidding partner acts required in the joint integration, and judge the
    joint diff against the union of the coupled members' scopes.

22. For `REVISE`, group 3 accepted a deferred `MODIFY` or scope-changing
    `RECLASSIFY` action naming this deliverable. The [brief's restrictions](brief.md#required-fields)
    hold and the diff from the bound prior contract stays within
    `REVISION_SCOPE`. Existing IDs keep their meaning outside that scope.
    No ID is renumbered or reused. The closing `MODE=VERIFY` passes.

Any failure produces a failed return and rerun requirements; it does not
silently weaken the acceptance gate.
