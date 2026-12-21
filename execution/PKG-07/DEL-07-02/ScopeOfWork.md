---
schema: chirality-deliverable-sow/v1
deliverable_id: DEL-07-02
package_id: PKG-07
decomposition_basis: execution/_Decomposition/PROJECT_DECOMP.md
project_scope_refs: [SOW-0040, SOW-0042, SOW-0055, SOW-0056, SOW-0057, SOW-0058, SOW-0081]
package_objective_refs: [OBJ-002, OBJ-005, OBJ-006, OBJ-007, OBJ-008]
---

# A result a practitioner can question

## Purpose and Objective Traceability

Two wells show zero exceedances. Can a practitioner tell which had no
results, challenge the advice and see what changed? This is the displayed
result test of OBJ-007 in the [integrated path](../../_Decomposition/PROJECT_DECOMP.md#examination-and-integrated-path).
The application method maintainer carries [PRD](../../../docs/PRD.md)
LIB-02, LIB-03, LIB-06 and LIB-07 through V3.

[SOW-0081](../../_Decomposition/ScopeLedger.csv) serves OBJ-002 and OBJ-007.
A recipient can exercise the build skill while the accepted input
boundary and the independence of the conformance cases remain intact.

## Deliverable Definition — Ontology

- **OUT-001** — The [build method](../../../skills/data-app-build/SKILL.md) and [builder input contract](../../../skills/data-app-build/resources/builder-input-contract.md) for App and independent use (SOW-0055, SOW-0056). Include the build skill and its isolated handoff.
- **OUT-002** — Independently prepared conformance cases and exercised example builds showing what reaches the practitioner before and after a change (SOW-0040, SOW-0042, SOW-0057, SOW-0058).
- **CLM-001** — DEL-07-01 supplies the specification, its locked resources and the route for revision. The host chooses presentation, the practitioner judges reliance and the application owner decides acceptance, deployment and release separately.

## Completion and Reliance Basis — Epistemology

- **REQ-001** — Derive application behaviour solely from the accepted specification and what its lock identifies. Verify coverage, portability and target capability before freezing tests. Return missing decisions to specification design.
- **REQ-002** — Separate suite authorship, building and independent examination. Show conformance for the exact build and coverage tested, including the calculations the application calls.
- **REQ-003** — Let a practitioner trace a displayed result, discover when its assumptions fail and challenge the design. Carry the response through a revised working build.

- **AC-001** — An isolated copy verifies at the locked relative paths with no access to the author's tree. Unsupported, incomplete, altered or nonportable inputs stop admission with reasons. The builder uses no design notes or reference application and returns ambiguities with the affected element and consequence.
- **AC-002** — A contributor other than the builder derives the suite from the admitted closure. An examiner who wrote neither suite nor build checks each expected result and coverage of every accepted element in scope before the suite is frozen by hash and building begins.
- **AC-003** — The whole frozen suite passes on the identified tree. An independent examiner traces elements to code and tests, finds any unexplained behaviour and shows that the tests detect plausible defects in the actual application.
- **AC-004** — From the delivered view a practitioner can recover sources, observations, coverage, rule, assumptions and limits, distinguish tested below the limit from no results returned and explain when a correct computation no longer answers the question.
- **AC-005** — A material challenge returns to DEL-07-01. A newly accepted specification, independently updated and examined tests frozen before rebuilding, and a conforming revised build let another user recognize the changed distinction and remaining limits.

- **REQ-004** — Supply each method in OUT-001 as an independently selectable Agent Skill with one maintained `SKILL.md` and explicit `execution.json`. Retain its decisions, examples, method identity under LIB-07, supporting resources, verifiable prerequisites and effective limits under [LIB-14 and LIB-15](../../../docs/PRD.md#lib-14--find-and-develop-a-method).
- **AC-006** — The recipient can identify when to use each skill, its contribution, participants, enforceable limits, decisions left to them, evidence of prior use and related expressions. The builder still works from the admitted handoff alone. The recipient can distinguish missing observations from tested results without consulting the author. Identify lost uses and withhold reliance on an unsafe selection. A successful format check alone is insufficient.

## Production and Verification Method — Praxeology

Use public or invented data on a new question. Keep a draft or partial
result labelled with its actual standing. The builder cannot change the
suite. A suite defect goes to its author for correction with the examiner's
agreement, a new version and a full rerun. A change of specified meaning
requires a successor specification.

- **VER-001** — Executable check of isolated admission against the accepted hashes and builder preconditions P1 through P6. Try an outside path, missing or changed member, blocking gap and unsupported capability. Judgment by the independent examiner on the builder's actual inputs and response to an ambiguity.
- **VER-002** — Judgment by the independent examiner on the suite against the accepted closure. Enumerate elements from the specification, derive expectations independently of build output, and check authorship and the freeze before implementation.
- **VER-003** — Executable check by the build integrator who recomputes tree and suite hashes and reruns the full suite on that tree, including failure states and specified viewports. Comparison with a named reference, the closure's independent answers at the pinned entry points within justified tolerances. Judgment by the examiner on the running application, element map in both directions and tests on copies with a changed threshold or label.
- **VER-004** — Judgment by a practitioner using only the delivered result and its accessible sources. Present the two zeros, then change the intended use while keeping observations fixed. Ask what action the evidence supports and why.
- **VER-005** — Comparison with a named reference, the original build and the practitioner's challenge. Repeat admission, suite examination, conformance and independent review on the successor. Judgment by another user on both results without the designer's explanation.

- **VER-006** — Comparison with a named reference under DEL-05-01/REQ-002. When changing build guidance, supplied cases or how the builder reads the locked specification, identify affected named consumers from actual uses, even without a selected release claim. An independent examiner runs each affected consumer's maintained reader or fixtures at an identified revision against the exact candidate. Report reader failures and unverified coverage. Except for the v5.0.0 method change, hold unresolved or incompatible changes until a supported path or coordinated adapter exists.

- **VER-007** — Comparison with a named reference, the [Library 4.1.0 selection](../../../docs/PRD.md#lib-07--support-work-from-intent-through-change) and each method's identified working case. Try the accepted build with its frozen independent suite. Withhold a locked member and vary one assumption in the well case. Compare what the recipient can see before and after the revision. For V8 select each skill in a clean extraction. Compare its origin, resources, external links, command bindings, eligible roles and effective limits with the identified control. Require refusal without fallback on missing support, a lost restriction or a legacy selection. For V10 vary a related expression and trace the consequence both ways. For changed conduct use V4 with a fresh agent on a failure and a prior success. Have the receiving practitioner judge any change in interpretation.

## Governing Values and Decisions — Axiology

- **AX-001** — Shorten the route from a displayed number to its grounds without hiding missing observations, weakening independent tests or taking the decision from the practitioner.

## Output and Evaluation Matrix

| Output | Objective refs | Requirement/claim refs | Acceptance refs | Verification refs | Evidence expectation |
|---|---|---|---|---|---|
| OUT-001 | OBJ-005, OBJ-007 | REQ-001, CLM-001 | AC-001 | VER-001, VER-006 | Relocated inputs, refusal reasons and the returned decision |
| OUT-001 | OBJ-007 | REQ-002 | AC-002 | VER-002, VER-006 | Independent derivation and review against accepted coverage before the frozen suite was used |
| OUT-002 | OBJ-007 | REQ-002 | AC-003 | VER-003, VER-006 | Tree and suite identities, rerun, mutation failures and examined discrepancies |
| OUT-002 | OBJ-006, OBJ-007 | REQ-003, CLM-001 | AC-004 | VER-004, VER-006 | The recipient's interpretation against actual sampling coverage and the changed use |
| OUT-002 | OBJ-007, OBJ-008 | REQ-001, REQ-002, REQ-003 | AC-005 | VER-005, VER-006 | Successor tests and results tied to the change and the next user's account |
| OUT-001 | OBJ-002, OBJ-007 | REQ-004 | AC-006 | VER-007, VER-006 | An isolated build preserves the handoff, independent suite and recipient challenge. |
