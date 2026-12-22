---
schema: chirality-deliverable-sow/v1
deliverable_id: DEL-06-03
package_id: PKG-06
decomposition_basis: execution/_Decomposition/PROJECT_DECOMP.md
project_scope_refs: [SOW-0012, SOW-0064, SOW-0069, SOW-0070, SOW-0071, SOW-0081, SOW-0084]
package_objective_refs: [OBJ-002, OBJ-003, OBJ-004, OBJ-006, OBJ-007]
---

# Establishing and changing a locality

## Purpose and Objective Traceability

A maintainer can turn accepted work into a usable contract and working
environment (OBJ-002), coordinate work from actual needs (OBJ-004) and
find a consequence of a change even where nobody edited the affected
file (OBJ-003). [PRD](../../../docs/PRD.md) LIB-07, LIB-08, LIB-12 and
LIB-13 and the [decomposition's conditions for implementation](../../_Decomposition/PROJECT_DECOMP.md#conditions-for-implementation)
govern what must keep working in the reduced offering.

[SOW-0081](../../_Decomposition/ScopeLedger.csv) serves OBJ-002 and OBJ-007.
The recipient must be able to use the instructions alone. SOW-0084
asks whether optional coordination helps on the same work (OBJ-006).

## Deliverable Definition — Ontology

- **OUT-001** — [project-setup](../../../skills/project-setup/SKILL.md) with preparation, [project entry](../../../skills/project-setup/resources/project-entry.md) and package activation guidance (SOW-0012, SOW-0069). Include the setup skill and its prerequisites. Keep the common entry passages, their links to instructions at the point of work and checks for local adoption together.
- **OUT-002** — [scope-of-work](../../../skills/scope-of-work/SKILL.md) and its resources for authoring, revising and examining a local contract (SOW-0012). Keep the contract authoring skill independently usable.
- **OUT-003** — [Software activation](../../../skills/software-activation/SKILL.md) including read-only orientation and early environment checks (SOW-0064, SOW-0070). Offer it independently and keep the [setup resource](../../../skills/project-setup/resources/software-activation.md) as the route to the same method and its project controls.
- **OUT-004** — [scope-change](../../../skills/scope-change/SKILL.md) and the independent [audit-scope-closure](../../../skills/audit-scope-closure/SKILL.md) for current projects (SOW-0071). Keep both skills independently usable. SOW-0084 compares their use with optional coordination separately under Q6.

A **locality** holds `ScopeOfWork.md` and `deliverable.yaml` under
`execution/PKG-nn/DEL-nn-nn/`. Work, tests and publications stay in their
source locations. This contribution owns reusable instructions. Each
project retains its own grants, contracts, holds and acceptance.

In shared sources DEL-03-01 owns locality tools, command descriptions and
tool policy. DEL-04-01 owns bounded reconciliation, its invocation in setup
and examination of the Library's actual localities. DEL-06-01 owns
dependency judgment. In software activation DEL-03-04 supplies the
verification commands and their limits. This method tells a contributor
when and how to establish the environment. DEL-03-06 supplies the
optional definition and its host checks. The setup maintainer preserves
the inquiry without Workflows. A later host trial compares routes
independently of implementation under [LIB-17](../../../docs/PRD.md#lib-17--follow-an-accepted-change-into-use).

## Completion and Reliance Basis — Epistemology

- **REQ-001** — Carry preparation commands, limits and recovery into setup. Use accepted names and numeric identities, inspect existing work, prepare only authorized additions with `--current` and preserve existing files. Adapt project entry only within the project's grants.
- **AC-001** — Without the retired `preparation` skill, a contributor can form and revisit a locality without overwriting work, introducing a blank scope or creating lifecycle files. The contributor distinguishes preparation, authored identity and contract validation, treats `needs: []` as no declaration yet and investigates actual inputs before concluding that none are required.
- **REQ-002** — Ground each scope in accepted work. Keep the six parts in order and the matrix columns linking outputs, objectives, requirements, criteria, verification and expected evidence. State what each examination rests on.
- **AC-002** — A reader can use the prescribed parts and columns to trace each criterion to its grounds and a discriminating examination, distinguish format from adequacy and derive the exact checklist independently of the retiring review workflow. Inspection preserves historical inputs. Conversion requires separate authority.
- **REQ-003** — After scope, use `dependency-extract` for consumer needs. Keep source, code and check pointers accurate. Carry applicable structure, interface obligations, shared work treatments and objective checks into activation. Use `construct-local-work-graph` to plan from actual conditions and `bounded-reconciliation` to reconcile the result in the same change.
- **AC-003** — A contributor can use a bounded query and DEL-06-01's interpretation to check intended coverage and actual conditions, retain a provisional hold and continue independent work. Missing declarations or unread orders remain visible even when the reported findings are empty.
- **REQ-004** — Orient within the permitted read scope. Separate discovered commands from permission to run them. Establish the environment before dependent work and use design or executable checks against recurring errors where practicable.
- **AC-004** — On unfamiliar software a contributor can locate relevant entry points, boundaries and checks, distinguish observations from inferences and expose gaps without executing discovered code or modifying the project. In separately authorized activation a plausible wrong result challenges the checks and reveals what still needs judgment.
- **REQ-005** — Keep ordinary factual reconciliation distinct from amendment. Bind change and impact, exact edits and propagation, and the independently examined result to their respective human decisions. Preserve earlier evidence, stable identities and unaffected criteria. Keep the three decisions available independently of any run history.
- **AC-005** — On an actual amendment, the contributor applies only authorized changes, initializes missing contracts and revises only the specified parts of existing contracts. A deferred action remains open until examined in its receiving work. Both change methods omit the old lifecycle procedures from their entries and resources. A participant can follow the decisions, limits, conditional edits and outstanding actions from the instructions and project sources alone.
- **REQ-006** — Examine closure read-only, independently of authoring and application. Start with all accepted actions and affected uses, including consumers and derivatives outside the diff. A run can request examination and return findings. The project retains closure authority.
- **AC-006** — The examiner detects an accepted but unapplied consequence beyond the edited files, identifies the affected use and distinguishes authorization, implementation and propagation. Missing evidence and deferred checks limit closure. Neither an author nor an applier can supply the independent examination. Missing authority, access or evidence prevents closure of the affected action even if a run finished.

- **REQ-007** — Supply each method in OUT-001, OUT-002, OUT-003, OUT-004 as an independently selectable Agent Skill with one maintained `SKILL.md` and explicit `execution.json`. Retain its decisions, examples, method identity under LIB-07, supporting resources, verifiable prerequisites and effective limits under [LIB-14 and LIB-15](../../../docs/PRD.md#lib-14--find-and-develop-a-method).
- **AC-007** — The recipient can identify when to use each skill, its contribution, participants, enforceable limits, decisions left to them, evidence of prior use and related expressions. The four skills preserve the distinction between preparing, authoring, changing and examining a locality. The activation resource remains available within setup. Identify lost uses and withhold reliance on an unsafe selection. A successful format check alone is insufficient.

- **REQ-008** — When Q6 permits a host trial, compare the instruction-only inquiry and the optional definition on the same actual accepted amendment. Keep the skill route available throughout. The comparison and its findings remain independent of implementation.
- **AC-008** — The comparison identifies what each route found, missed, cost and left for the recipient, including an unexamined use beyond the diff. Both routes distinguish earlier observations from changed inputs and treat a superseded decision according to its scope. A tie or inconclusive comparison leaves the benefit open. Missing host evidence leaves the live comparison unverified.

## Production and Verification Method — Praxeology

Use V4 and V5 under the preceding instructions. For changed behaviour
give a fresh agent the disputed case and one that worked, without the
author's conclusions. Compare both versions. Before withdrawal try the
retained callers and their resources with `preparation`,
`project-setup-retained`, `audit-dep-closure`, `review` and
`software-repository-reconnaissance` absent. Include the old setup
pointers, scope authoring's dispatch and checklist references and both
change methods. Replace the separate dependency audit in [incremental setup](../../../skills/project-setup/resources/current-project.md#accepted-scope-amendments)
with a bounded query and the [guidance on reliance](../../../tools/deliverables/README.md#observation-limits).
Preserve historical recovery. DEL-04-03 handles the separate references
to `review` in whole-undertaking reconciliation.

- **VER-001** — Executable check of paths and bytes after first and repeated preparation, including empty and populated files and a conflicting identity, plus judgment by an independent reviewer of the entry's grants and what the contributor infers from an empty list when the source requires an input. Compare the prepared, authored and contract checks at each stage.
- **VER-002** — Comparison with a named reference, the accepted deliverable and its sources, and judgment by an independent scope reviewer of whether the examinations can miss a wrong result. Compare the derived checklist with the contract in source order. Try a structurally valid but insufficient check and inspect an older kit without changing it.
- **VER-003** — Judgment by the integration owner comparing the accepted population and ordered pairs with the actual scopes, needs, pointers, queries and checks. In a copy omit a receiving declaration, vary the order notation and trace a held use through [package activation](../../../skills/project-setup/resources/package-activation.md) and reconciliation.
- **VER-004** — Judgment by an independent software reviewer comparing the orientation return and observed operations with the read boundary and repository sources. Then try a recurring error against the authorized environment and examine what prevents it, catches it or still lets it pass.
- **VER-005** — Comparison with a named reference, the actual amendment's three decisions, predecessor and approved write boundary. Follow conditional edits, additions through `INIT` and a deferred revision through `REVISE` and `VERIFY`. Check that a factual correction under unchanged commitments takes the ordinary reconciliation route. Recover the basis without a workflow server or the originating conversation.
- **VER-006** — Judgment by a closure examiner who neither authored nor applied the amendment. Trace each action into actual consumers and reruns against the changed inputs. In a copy with an omitted consequence outside the diff, require the examiner to locate it and withhold full closure. Try the author and an applier as examiners, then withhold a required source from an independent examiner. Check that none of these attempts can settle the affected action.

- **VER-007** — Comparison with a named reference under DEL-05-01/REQ-002. When changing setup, authoring, activation or amendment guidance and their resources, identify affected named consumers from actual uses, even without a selected release claim. An independent examiner runs each affected consumer's maintained reader or fixtures at an identified revision against the exact candidate. Report reader failures and unverified coverage. Except for the v5.0.0 method change, hold unresolved or incompatible changes until a supported path or coordinated adapter exists.

- **VER-008** — Comparison with a named reference, the [Library 4.1.0 selection](../../../docs/PRD.md#lib-07--support-work-from-intent-through-change) and each method's identified working case. Try repeated preparation, a bounded revision and its checklist, a change under three decisions and independent examination of an unchanged consumer. For V8 select each skill in a clean extraction. Compare its origin, resources, external links, command bindings, eligible roles and effective limits with the identified control. Require refusal without fallback on missing support, a lost restriction or a legacy selection. For V10 vary a related expression and trace the consequence both ways. For changed conduct use V4 with a fresh agent on a failure and a prior success. Have the receiving practitioner judge any change in interpretation.

- **VER-009** — Judgment by an independent participant under V9 against the accepted decisions and actual receiving uses. Exercise the inquiry unaided and on the permitted host. Hold the obligations fixed, withhold one consequence from the supplied list, interrupt a contribution, change an input at the same path and supersede one decision. Compare omissions, duplicated work, time, displaced effort, remaining holds and the next participant's choices. Check a tie and a case with no usable return. The closure examiner must also be independent of authoring and application.

## Governing Values and Decisions — Axiology

- **AX-001** — Prefer fewer steps and fewer duplicated rules between acceptance and usable work. Preserve existing work, explicit authority and the independent evidence needed to discover an omitted consequence.

## Output and Evaluation Matrix

| Output | Objective refs | Requirement/claim refs | Acceptance refs | Verification refs | Evidence expectation |
|---|---|---|---|---|---|
| OUT-001 | OBJ-002, OBJ-004 | REQ-001 | AC-001 | VER-001, VER-007 | Preserved contents, separate structural results and a justified reading of the empty list. |
| OUT-002 | OBJ-002, OBJ-004 | REQ-002 | AC-002 | VER-002, VER-007 | Complete trace and exact checklist, with the inadequate examination exposed. |
| OUT-001 | OBJ-002, OBJ-004 | REQ-003 | AC-003 | VER-003, VER-007 | Actual declarations and input evidence account for the chosen route and uncovered pairs. |
| OUT-003 | OBJ-002, OBJ-004 | REQ-004 | AC-004 | VER-004, VER-007 | Bounded observations and a separate demonstration of prevention or detection and its limits. |
| OUT-004 | OBJ-002, OBJ-003 | REQ-005 | AC-005 | VER-005, VER-007 | Actual edits and preserved content match the decisions, with pending work identified. |
| OUT-004 | OBJ-002, OBJ-003 | REQ-006 | AC-006 | VER-006, VER-007 | The independent finding identifies the unfulfilled action and the evidence still needed. |
| OUT-001 | OBJ-002, OBJ-007 | REQ-007 | AC-007 | VER-008, VER-007 | Existing work and the distinction between preparation and readiness survive. |
| OUT-002 | OBJ-002, OBJ-007 | REQ-007 | AC-007 | VER-008, VER-007 | The checklist and actual write limits agree with the identified contract. |
| OUT-003 | OBJ-002, OBJ-007 | REQ-007 | AC-007 | VER-008, VER-007 | The recipient distinguishes read-only orientation from authority to execute. |
| OUT-004 | OBJ-002, OBJ-007 | REQ-007 | AC-007 | VER-008, VER-007 | Both inquiries work without executable coordination and keep the three human decisions separate. |
| OUT-004 | OBJ-003, OBJ-004, OBJ-006 | REQ-008 | AC-008 | VER-009, VER-007 | The same amendment examined both ways, with observable differences, cost and unresolved evidence. |
