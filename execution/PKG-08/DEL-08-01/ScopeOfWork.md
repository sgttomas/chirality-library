---
schema: chirality-deliverable-sow/v1
deliverable_id: DEL-08-01
package_id: PKG-08
decomposition_basis: execution/_Decomposition/PROJECT_DECOMP.md
project_scope_refs: [SOW-0039, SOW-0040, SOW-0043]
package_objective_refs: [OBJ-006, OBJ-007, OBJ-008]
---

# Teaching a distinction

## Purpose and Objective Traceability

What could a check miss even when it reports no problems? The teaching
maintainer helps a learner test a rule, challenge it and explain the next
decision. This carries OBJ-008 in the [integrated path](../../_Decomposition/PROJECT_DECOMP.md#examination-and-integrated-path)
under [PRD](../../../docs/PRD.md) LIB-02 to LIB-04 and V2. DEL-08-02
examines what happens on later work elsewhere.

## Deliverable Definition — Ontology

- **OUT-001** — [Course units](../../../docs/human-team-courses/README.md), cases, instructor guidance and lessons drawn from identified [books and manuals](../../../docs/alignment-manual/README.md) (SOW-0039, SOW-0043).
  [Beginning before you can specify](../../../docs/human-team-courses/extended-agency/course-01.md) and the [common teaching guide](../../../docs/human-team-courses/extended-agency/instructor-guide.md) let an engineer practise directing an agent in their own discipline or on a supplied case. These first readings have their own entry and leave the Project Practice assessments unchanged.
- **OUT-002** — Worked examples and counterexamples that carry a judgment from one form or field into another (SOW-0040, SOW-0043).
- **CLM-001** — Authors and custodians retain their works and editions. DEL-05-01 handles rendering and publication preparation. The lesson confers no professional authority.

## Completion and Reliance Basis — Epistemology

- **REQ-001** — Make the claim, source, standing, assumptions and limits available to someone studying alone or with an agent. Let the learner compare two readings whose consequences differ.
- **REQ-002** — Show what can disappear when a judgment becomes a rule in a tool. Give the learner a chance to challenge it before seeing an answer and to offer a counterexample for correction.

- **AC-001** — A learner can find the grounds for each reading, distinguish a constructed case or historical procedure from a current instruction, and identify a decision the difference could change. Historical examples lead to the cited edition. Current steps remain usable when a method retires.
- **AC-002** — The V2 lesson lets a learner distinguish a clean comparison from a missed one through the caller's result, keep the original and offer a counterexample without publishing it. A warranted correction reaches the lesson with both the revealing failure and a case that worked.
- **AC-003** — In an unfamiliar case outside the original domain, a new learner identifies what the apparent rule misses and explains a justified next choice or how to resolve the remaining uncertainty without the author's answer.

## Production and Verification Method — Praxeology

Keep the learner's attempt distinct from worked answers and instructor
help. Change the case enough to make recall insufficient.

- **VER-001** — Comparison with a named reference, the editions and methods cited in the [course references](../../../docs/human-team-courses/references.md). Follow each affected passage from the lesson to its source and try current steps in the selected offering. Judgment by a learner on where the readings lead to different actions.
- **VER-002** — Comparison with a named reference, the declared pairs and actual needs in the [setup fixture](../../../tools/validation/test_validate_setup_crosschecks.py). Try a local variation with `>`, `→`, `⇒`, a missing need and prose with no order. Swap which pair goes unread while holding the count fixed. Follow the returned challenge through the caller and lesson and repeat the working and failing cases.
- **VER-003** — Judgment by an instructor on a fresh learner's explanation. For example, move from checking orders to [Alder Creek](../../../docs/human-team-courses/courses/10-assurance-handover.md#alder-creek-try-to-pass-with-a-wrong-result) and move a calculation beyond the check's reach. Withhold the solution and ask what to examine before issue.

## Governing Values and Decisions — Axiology

- **AX-001** — Prefer a shorter case that exposes the decision with less prompting while preserving the source's limits and the learner's freedom to disagree.

## Output and Evaluation Matrix

| Output | Objective refs | Requirement/claim refs | Acceptance refs | Verification refs | Evidence expectation |
|---|---|---|---|---|---|
| OUT-001 | OBJ-006, OBJ-008 | REQ-001, CLM-001 | AC-001 | VER-001 | Source passages, standing of each reading and a consequential difference |
| OUT-002 | OBJ-006, OBJ-007 | REQ-002 | AC-002 | VER-002 | Expected and examined pairs against what the reader can identify before and after the correction |
| OUT-002 | OBJ-006, OBJ-008 | REQ-001, REQ-002 | AC-003 | VER-003 | Learner's own reasoning against the changed facts, with any assistance identified |
