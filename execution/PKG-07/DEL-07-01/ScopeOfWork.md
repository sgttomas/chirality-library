---
schema: chirality-deliverable-sow/v1
deliverable_id: DEL-07-01
package_id: PKG-07
decomposition_basis: execution/_Decomposition/PROJECT_DECOMP.md
project_scope_refs: [SOW-0009, SOW-0024, SOW-0041, SOW-0055, SOW-0056, SOW-0057, SOW-0058, SOW-0081]
package_objective_refs: [OBJ-001, OBJ-002, OBJ-005, OBJ-006, OBJ-007, OBJ-008]
---

# A defensible application specification

## Purpose and Objective Traceability

Can a designer show why a calculation answers the practitioner's question
and give another person enough to build it? Under the [allocation](../../_Decomposition/PROJECT_DECOMP.md#8-deliverables-and-formation-obligations)
and [PRD](../../../docs/PRD.md) LIB-03, LIB-07, LIB-09, LIB-10 and LIB-12, the
data design maintainer supplies this route for App and independent use.
V3 follows a new question through a build and a challenge to its assumptions.

[SOW-0081](../../_Decomposition/ScopeLedger.csv) serves OBJ-002 and OBJ-007.
The three skills must keep the engineering basis, independent answers
and specification checks usable together without changing numerical meaning.

## Deliverable Definition — Ontology

- **OUT-001** — The [domain intake](../../../skills/domain-knowledge-intake/SKILL.md), [analysis binding](../../../skills/analysis-binding/SKILL.md) and [specification](../../../skills/data-app-spec/SKILL.md) methods, with known-answer guidance and worked examples (SOW-0055, SOW-0057). Offer each of the three methods as a skill with its supporting material.
- **OUT-002** — The versioned ontologies, pattern catalogue and schema projections (MOD-10, IF-17), design and specification checks and their usage guidance (MOD-11, IF-18). These serve SOW-0009, SOW-0024, SOW-0041 and SOW-0055.
- **OUT-003** — The means to freeze and revise a specification and hand it on with its identified resources (MOD-11, IF-19, SOW-0056, SOW-0058).
- **CLM-001** — The closure comprises the canonical specification, its lock and the resources it pins. The human accepts identified coverage for a stated use. DEL-07-02 examines build conformance. App controls presentation and practitioners decide reliance.

## Completion and Reliance Basis — Epistemology

- **REQ-001** — Trace the intended use, non-uses and consequential choices to the question, evidence and actual rulings. Ground domain rules, units, parameters and conflicts in identified sources. Keep uncertainty visible.
- **REQ-002** — Bind each analysis to an applicable method and a pinned implementation with typed inputs, preconditions, failure messages and result meaning. Establish numerical correctness separately from applicability and design adequacy.
- **REQ-003** — Let a caller reproduce the formats, run each tool and identify coverage, omissions, effects, failure and recovery. Keep validation, trace, rulings, buildability and acceptance distinct.
- **REQ-004** — Hand off an independently examined, accepted and portable closure for a build intended for acceptance. Any change to accepted bytes requires a successor and a new decision. Preserve the predecessor.

- **AC-001** — A new question on public or invented data leads to a ruled design and a buildable specification accepted for a stated use. Each need traces to an answer or a gap outside that coverage. A competent reviewer can explain where the method applies and which observations, assumptions and limits the view must reveal.
- **AC-002** — An examiner independent of the binding author checks every bound calculation against independent answers with justified tolerances and catches a plausible wrong binding. A missing component goes to software decomposition with its interface, behaviour and known-answer obligations before build.
- **AC-003** — All three schemas reproduce from the designated ontologies and imports, retaining versions and source identities. An operator can use the tools with the stated dependencies from ordinary files and knows how to recover when a resource is missing.
- **AC-004** — A caller can distinguish invalid input, complete trace with outstanding rulings, valid specification with blocking gaps and buildable coverage. A zero exit cannot hide a missed check or allow an incomplete build.
- **AC-005** — The accepted candidate binds the canonical bytes, validation, member roles, sizes and hashes through its manifest and lock. A recipient can verify every required member at its relative path without the author's tree. Incomplete or nonportable candidates are refused for build.
- **AC-006** — A challenged assumption reaches the design, affected bindings and specification. The successor has its own examination, acceptance boundary and lock. The original lock and accepted bytes remain recoverable unchanged.

- **REQ-005** — Supply each method in OUT-001 as an independently selectable Agent Skill with one maintained `SKILL.md` and explicit `execution.json`. Retain its decisions, examples, method identity under LIB-07, supporting resources, verifiable prerequisites and effective limits under [LIB-14 and LIB-15](../../../docs/PRD.md#lib-14--find-and-develop-a-method).
- **AC-007** — The recipient can identify when to use each skill, its contribution, participants, enforceable limits, decisions left to them, evidence of prior use and related expressions. A recipient can distinguish an unresolved ruling, a wrong calculation and a broken lock even when trace coverage is complete. Identify lost uses and withhold reliance on an unsafe selection. A successful format check alone is insufficient.

## Production and Verification Method — Praxeology

Use the [review appropriate to the consequence](../../../skills/data-app-spec/resources/gates.md).
Verify extracted numerical inputs independently of extraction. Check the
actual human decisions separately from the records the tools can read.

- **VER-001** — Judgment by the domain reviewer and independent specification examiner on the original question, source editions, data contract, alternatives, rulings and resulting views. Trace needs both ways, vary an applicability condition and confirm buildability and the human's decision for the same coverage.
- **VER-002** — Comparison with a named reference for each calculation under the [known-answer guidance](../../../skills/analysis-binding/resources/kat.md). Identify the independent source and precision, run the pinned entry point with correct and wrong bindings, and inspect the handoff with a bundle withheld. Require substantive grounds and examiner agreement for any changed expectation.
- **VER-003** — Executable check of the three [projection comparisons](../../../skills/data-app-spec/formats/PROJECTION.md), catalogue, examples and freeze operation without private inputs, credentials, sibling checkouts, host application or service. Judgment by an operator on documented commands, effects, failure and recovery with one resource withheld.
- **VER-004** — Executable check of design and specification reports and exits on malformed input, the [well design](../../../skills/data-app-spec/examples/gw-review.design.yaml) and its specification, and the buildable V3 case. Require the well reports to expose complete trace, outstanding rulings and blocking gaps even on exit zero. Run `tools/test_check_design.py` directly from the specification package.
- **VER-005** — Comparison with a named reference, the independently examined specification and its checkpoint B decision. Derive required members from the specification, revalidate the frozen JSON, verify roles and hashes, then relocate and recheck without the source tree. Try a missing member, changed bytes and a normative file outside the root.
- **VER-006** — Comparison with a named reference, the accepted predecessor and the practitioner's challenge. Follow the change through fresh checks and a new decision into the handoff to DEL-07-02. Recheck predecessor hashes.

- **VER-007** — Comparison with a named reference under DEL-05-01/REQ-002. When changing design and binding resources, schemas, checker results or locked inputs under IF-17 through IF-19, identify affected named consumers from actual uses, even without a selected release claim. An independent examiner runs each affected consumer's maintained reader or fixtures at an identified revision against the exact candidate. Report reader failures and unverified coverage. Except for the v5.0.0 method change, hold unresolved or incompatible changes until a supported path or coordinated adapter exists.

- **VER-008** — Comparison with a named reference, the [Library 4.1.0 selection](../../../docs/PRD.md#lib-07--support-work-from-intent-through-change) and each method's identified working case. Trace the source of a disputed domain rule, test an analysis binding against an independent answer and relocate a frozen specification. Exercise the format projections, direct design checks and locked relative paths from the `skills/data-app-spec/` package using its `formats/` and `tools/` directories. For V8 select each skill in a clean extraction. Compare its origin, resources, external links, command bindings, eligible roles and effective limits with the identified control. Require refusal without fallback on missing support, a lost restriction or a legacy selection. For V10 vary a related expression and trace the consequence both ways. For changed conduct use V4 with a fresh agent on a failure and a prior success. Have the receiving practitioner judge any change in interpretation.

## Governing Values and Decisions — Axiology

- **AX-001** — Prefer fewer places to state a rule by deriving schemas from their sources. Never lose the grounds, uncertainty or authority behind a choice to simplify the handoff.

## Output and Evaluation Matrix

| Output | Objective refs | Requirement/claim refs | Acceptance refs | Verification refs | Evidence expectation |
|---|---|---|---|---|---|
| OUT-001 | OBJ-006, OBJ-007 | REQ-001, REQ-002 | AC-001 | VER-001, VER-007 | Source comparisons, review of suitability and gaps by use |
| OUT-001 | OBJ-007 | REQ-002 | AC-002 | VER-002, VER-007 | Independent values, observed discrepancies and missing component work |
| OUT-002 | OBJ-001, OBJ-002, OBJ-005, OBJ-007 | REQ-003 | AC-003 | VER-003, VER-007 | Reproduced schemas, import identities and observed tool behaviour |
| OUT-002 | OBJ-007 | REQ-003 | AC-004 | VER-004, VER-007 | Verdicts and coverage against known omissions and mutations |
| OUT-003 | OBJ-005, OBJ-007 | REQ-004, CLM-001 | AC-005 | VER-005, VER-007 | Verified relocated closure and specific reasons for refusal |
| OUT-003 | OBJ-007, OBJ-008 | REQ-004, CLM-001 | AC-006 | VER-006, VER-007 | Both accepted bases, changed use and affected resources |
| OUT-001 | OBJ-002, OBJ-007 | REQ-005 | AC-007 | VER-008, VER-007 | The three skills use the required inputs and tools at their declared locations and apply the intended admission limits. |
