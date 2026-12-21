---
schema: chirality-deliverable-sow/v1
deliverable_id: DEL-06-02
package_id: PKG-06
decomposition_basis: execution/_Decomposition/PROJECT_DECOMP.md
project_scope_refs: [SOW-0011, SOW-0059, SOW-0060, SOW-0061, SOW-0081]
package_objective_refs: [OBJ-002, OBJ-004, OBJ-007]
---

# Division of an undertaking

## Purpose and Objective Traceability

A team can divide a study and the software it uses while keeping each
result open to its own examination. A maintainer can revise the common
method (OBJ-002), participants can see whose work and which inputs make
an examination possible (OBJ-004), and a recipient can judge what the
division leaves unresolved (OBJ-007).

[PRD LIB-07 and V4](../../../docs/PRD.md#lib-07--support-work-from-intent-through-change)
and the [decomposition](../../_Decomposition/PROJECT_DECOMP.md#8-deliverables-and-formation-obligations)
settle the division. Under Q1 use project decomposition for the mixed
undertaking and software examinations for its executable parts.

[SOW-0081](../../_Decomposition/ScopeLedger.csv) serves OBJ-002 and OBJ-007.
A mixed undertaking can use both skills without changing its project
identities or conflating the two acceptance decisions.

## Deliverable Definition — Ontology

- **OUT-001** — Common guidance derived from [software-decomp](../../../skills/software-decomp/SKILL.md), reached through both named methods with their contracts, resources and representative cases (SOW-0011, SOW-0059). Include the shared method in both skills from one maintained source.
- **OUT-002** — [project-decomp](../../../skills/project-decomp/SKILL.md) for accountable disciplines, kinds of work product and individual artifacts (SOW-0060). Preserve the project skill and its register bindings.
- **OUT-003** — The software specialization, including [product structure](../../../skills/software-decomp/resources/product-structure.md), allocation, order, depth and examination of a working path (SOW-0061). Preserve the software skill and its structural examinations.

The project using a method owns its division and acceptance decisions.
DEL-04-02 maintains this Library's formation basis. DEL-06-03 receives
accepted work for setup. DEL-03-01 owns register and order recognition
and its documented limits, including command descriptions in the software
contract. Here the question is what the practitioner must examine even
when every readable row passes.

## Completion and Reliance Basis — Epistemology

- **REQ-001** — Both methods connect accepted purpose and intended improvement to stable scope identities, objectives, bounded contributions, responsibility, needed inputs and a way to examine each result. Preserve exclusions, unknowns and decision authority through independent audit and handoff.
- **AC-001** — From either entry a reader can recover the accepted portions, constraints and decision, account for each item in one package and trace a contribution back to its source. The recipient at setup can distinguish accepted work from open questions and read the applicable headings, register fields, numeric bindings and order notation.
- **REQ-002** — Preserve a single accountable design discipline per design package and group design work by the kind of output.
- **AC-002** — On a project spanning disciplines, a reader separates each discipline's responsibility and distinguishes a drawing set from its individual sheets. Adding another sheet of that kind creates no extra deliverable. The study remains examinable independently of the software.
- **REQ-003** — In software, distinguish the work from the product. Relate contributions to the modules they change, and required behaviour to the decisions hidden behind interfaces. Examine dependencies, shared edits, order and depth before relying on the division.
- **AC-003** — A reader can locate each behaviour and invariant, identify module stewards and interface definers, distinguish a use from a change and resolve or expose contention. A missing component retains its interface and known-answer obligations. The reader can detect an examination scheduled before its inputs, a later change that invalidates it and an interface that makes callers repeat an internal decision.
- **REQ-004** — Connect the proposed examinations to an integrated result. Identify the objective checks, their carriers, the thin end-to-end path where applicable and any core whose members can only be examined together.
- **AC-004** — On a software case with an integrated path, the receiving team can exercise the path through a real caller and distinguish what it proves from component checks, skipped comparisons and the order in which work was done.

- **REQ-005** — Supply each method in OUT-001, OUT-002, OUT-003 as an independently selectable Agent Skill with one maintained `SKILL.md` and explicit `execution.json`. Retain its decisions, examples, method identity under LIB-07, supporting resources, verifiable prerequisites and effective limits under [LIB-14 and LIB-15](../../../docs/PRD.md#lib-14--find-and-develop-a-method).
- **AC-005** — The recipient can identify when to use each skill, its contribution, participants, enforceable limits, decisions left to them, evidence of prior use and related expressions. The project entry preserves discipline, individual artifacts and project identifiers. The software entry retains work and product distinctions, order, depth and integrated examination. Identify lost uses and withhold reliance on an unsafe selection. A successful format check alone is insufficient.

## Production and Verification Method — Praxeology

Start from the [software method](../../../skills/software-decomp/resources/method.md)
and compare the [project method](../../../skills/project-decomp/resources/method.md)
before sharing guidance. Keep each route's decision evidence usable.
Try the order question from this division on both cases. What must be
available to examine the result, and what later change could invalidate it?

- **VER-001** — Judgment by an independent reviewer under V4. Trace shared guidance to the software method. Give a fresh agent at each revised entry a representative task without the author's conclusions. Compare each revision with its predecessor on a contested case and one that worked. Follow one item through both to its responsible contribution, inputs and examination. Check coverage both ways against the accepted scope, decisions and audit, then compare the handoff with what the register and setup checks read.
- **VER-002** — Comparison with a named reference, the project's design brief, discipline assignments and drawing list. Vary the number of sheets and introduce an interface with another discipline. Check responsibility, output kinds, instances and the separate study decision.
- **VER-003** — Judgment by an independent software reviewer comparing the proposed allocation with actual imports, callers, interfaces and checks. Try a shared edit, a missing prerequisite, a changed default and a duplicated rule. For the [specification handoff](../../../skills/data-app-spec/resources/contract.md#handoff-to-software-decomp), follow a missing component to the work that would establish its behaviour. Examine what each caller must know and how findings affect the proposal.
- **VER-004** — Judgment by the integration owner following a caller's request through the running product to the observed result against the accepted objective. Withhold one required comparison and check whether the recipient can detect the loss. Inspect the shared check for any coupled core.

- **VER-005** — Comparison with a named reference under DEL-05-01/REQ-002. When changing either decomposition entry, shared guidance or register contracts, identify affected named consumers from actual uses, even without a selected release claim. An independent examiner runs each affected consumer's maintained reader or fixtures at an identified revision against the exact candidate. Report reader failures and unverified coverage. Except for the v5.0.0 method change, hold unresolved or incompatible changes until a supported path or coordinated adapter exists.

- **VER-006** — Comparison with a named reference, the [Library 4.1.0 selection](../../../docs/PRD.md#lib-07--support-work-from-intent-through-change) and each method's identified working case. Compare the shared source and both distributed copies. Vary the number of drawings in a project case and a shared interface in a software case. For V8 select each skill in a clean extraction. Compare its origin, resources, external links, command bindings, eligible roles and effective limits with the identified control. Require refusal without fallback on missing support, a lost restriction or a legacy selection. For V10 vary a related expression and trace the consequence both ways. For changed conduct use V4 with a fresh agent on a failure and a prior success. Have the receiving practitioner judge any change in interpretation.

## Governing Values and Decisions — Axiology

- **AX-001** — Prefer less duplicated guidance and fewer distinctions a caller must learn. Keep every responsibility, specialist judgment and condition needed to examine the result, even when that warrants a separate treatment.

## Output and Evaluation Matrix

| Output | Objective refs | Requirement/claim refs | Acceptance refs | Verification refs | Evidence expectation |
|---|---|---|---|---|---|
| OUT-001 | OBJ-002, OBJ-004 | REQ-001 | AC-001 | VER-001, VER-005 | Both trials preserve the purpose, coverage, ownership, input conditions and means of examination. |
| OUT-002 | OBJ-004, OBJ-007 | REQ-002 | AC-002 | VER-002, VER-005 | The discipline and kind explain the division as instances vary. |
| OUT-003 | OBJ-004, OBJ-007 | REQ-003 | AC-003 | VER-003, VER-005 | Separate traces of work and behaviour expose order and depth findings and their disposition. |
| OUT-003 | OBJ-004, OBJ-007 | REQ-004 | AC-004 | VER-004, VER-005 | Observed end-to-end results and omissions are attributable to the checks and their carriers. |
| OUT-001 | OBJ-002, OBJ-007 | REQ-005 | AC-005 | VER-006, VER-005 | Both packages carry the same common method and their own resources. |
| OUT-002 | OBJ-002, OBJ-007 | REQ-005 | AC-005 | VER-006, VER-005 | Discipline and artifact identity survive a change in instance count. |
| OUT-003 | OBJ-002, OBJ-007 | REQ-005 | AC-005 | VER-006, VER-005 | A changed interface reaches a builder, caller and integrated check. |
