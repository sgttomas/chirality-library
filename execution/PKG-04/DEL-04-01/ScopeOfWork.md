---
schema: chirality-deliverable-sow/v1
deliverable_id: DEL-04-01
package_id: PKG-04
decomposition_basis: execution/_Decomposition/PROJECT_DECOMP.md
project_scope_refs: [SOW-0006, SOW-0007, SOW-0012, SOW-0013, SOW-0014, SOW-0045, SOW-0063, SOW-0078, SOW-0081]
package_objective_refs: [OBJ-002, OBJ-003, OBJ-004, OBJ-005, OBJ-007, OBJ-008, OBJ-009]
---

# DEL-04-01 — Reconciliation within a change

## Purpose and Objective Traceability

A correction reaches the people relying on the affected work. The change
integrator can trace it from its authority through the result, the evidence
and the descriptions people use, and identify anything still held for a
decision. This contribution carries the OBJ-003 examination across forms
and uses. It also checks the Library's own setup against the allocation.

Read [§§4–9](../../_Decomposition/PROJECT_DECOMP.md) with the
[scope ledger](../../_Decomposition/ScopeLedger.csv) and
[deliverable register](../../_Decomposition/Deliverables.csv), entry
`DEL-04-01_library-reconciliation`. Earlier R and A references retain
their [predecessor meanings](../../../docs/PRD.md#7-passage-to-the-successor).

| Scope item | What this deliverable contributes | Objectives | PRD |
|---|---|---|---|
| SOW-0006 | Diagnose the disagreement and establish the grounds and extent of repair | OBJ-002, OBJ-003 | LIB-05, LIB-07, LIB-13, V4 |
| SOW-0007 | Trace a practice to its expressions and uses in both directions | OBJ-003, OBJ-009 | LIB-05, LIB-13, LIB-14, V4, V7, V10 |
| SOW-0012 | Examine the actual Library localities against accepted work | OBJ-002, OBJ-004 | LIB-12, V4, V5 |
| SOW-0013 | Check consumer declarations and the evidence for reliance | OBJ-004, OBJ-007 | LIB-12, V4 |
| SOW-0014 | Revise the route from real conditions and integrate related contributions | OBJ-004 | LIB-12, V4 |
| SOW-0045 | Follow a returned counterexample to its source and dependent use | OBJ-003, OBJ-008 | LIB-04, LIB-05, V2 |
| SOW-0063 | Check the actual corrections against the ruling in the change | OBJ-002, OBJ-003 | LIB-07, LIB-13, V4 |
| SOW-0078 | Reconcile existing contracts, checks and consumers before departures | OBJ-003, OBJ-005 | §7, LIB-10, LIB-13, V4, V6, Q2 |

[SOW-0081](../../_Decomposition/ScopeLedger.csv) serves OBJ-002 and OBJ-007.
The same bounded inquiry should follow a method into all its expressions
and identify a stale use even when a local check passes.

## Deliverable Definition — Ontology

**Bounded reconciliation** compares a concrete result and its verification
with the holdings, scopes, needs and pointers the result affects. The
implementation owner makes the warranted edits before integration in the
pull request carrying the change.

A **holding** is an instruction, tool or publication the Library maintains. A
holding, scope, need or pointer is **affected** when the change makes what it
says untrue, incomplete or newly relevant. Affected items are found from the
assignment and the diff, following only the sources needed to establish what
the commitment or interface means.

**Missing behaviour** leaves a commitment unmet. A **stale description**
can be corrected where the intent and boundary hold. **Missing evidence**
leaves a claim unverified. An **unapplied decision** already has authority.
Trace what it settles into the places where it must take effect.

A **locality** is `execution/PKG-nn/DEL-nn-nn/`: the deliverable's scope in
`ScopeOfWork.md` and its needs and code and check pointers in
`deliverable.yaml`. A **need** is declared by its consumer and states the
input, its intended use or condition, the case or trigger, and the source or
unresolved binding. A need is not a supplier commitment and not a
finish-to-start constraint on a whole deliverable.

The **implementation owner** carries reconciliation into its assignments and
through repairs. The **integration owner** checks the combined result before
merge.

- **OUT-001** — The method at `skills/bounded-reconciliation/SKILL.md`, the reconciliation rule and pointer in [the work entry](../../../AGENTS.md#how-the-work-is-organised) and [its close](../../../AGENTS.md#before-you-finish), and the invocation passages in project-setup and its current-project, package-activation and project-entry resources. One route from each starting point. Include the bounded reconciliation skill and the sources needed at its points of use. Serves SOW-0006, SOW-0007, SOW-0063 and SOW-0081.
- **OUT-002** — In the same pull request, the implementation owner's warranted corrections to the affected holdings, scopes, needs and code and check pointers, including the consequences of a returned challenge. Bring any unresolved condition to its decision owner. A comparison warranting no edit needs only a reason in the return or pull request. Include the consequence for another expression of the same practice even where it is left unchanged. Serves SOW-0006, SOW-0007, SOW-0045, SOW-0063 and SOW-0078.
- **OUT-003** — The seven historical founding localities `execution/PKG-01/DEL-01-01/`, `execution/PKG-02/DEL-02-01/`, `execution/PKG-02/DEL-02-02/`, `execution/PKG-03/DEL-03-01/`, `execution/PKG-04/DEL-04-01/`, `execution/PKG-04/DEL-04-02/` and `execution/PKG-05/DEL-05-01/`, formed through the Library's own setup route. Each `ScopeOfWork.md` states the local goal, accepted scope and objective references, outputs, boundaries, acceptance criteria and verification; each `deliverable.yaml` carries the id, name, needs and code and check pointers. Serves SOW-0012.
- **OUT-004** — The consumer needs authored after the scopes of those seven localities at formation. Serves SOW-0013.
- **OUT-005** — An actual authorised action on accepted and set-up scope that shows local progress as PRD A3 describes it: chosen from the local goal, the evidence and a real input or use condition; a finding that changed the route or the understanding; the neighbouring uses examined. This is the action side of A3. Serves SOW-0014.
- **OUT-006** — The comparison of the actual selected successor localities and their needs with the accepted allocation, including gaps for each contributor to repair. Check the registered population separately from the scopes and declarations a tool happened to read. Serves SOW-0012, SOW-0013 and SOW-0014.

The [founding decision](../../_Decomposition/checkpoint_snapshots/GROUP3-20261101T011431Z/DECISION.md)
and [formation case](https://github.com/sgttomas/chirality-library/blob/1d536c58b787db14d544783667e0fbe4d8c44cbd/execution/PKG-04/DEL-04-01/Work/FormationAndReconciliation.md#actual-formation)
identify the subject of OUT-003 and OUT-004. DEL-03-02 was the separate
eighth locality of the [predecessor](../../_Decomposition/_LATEST_ACCEPTED.md).
OUT-006 takes its population from the register and authorised selection.
Compare the 24 localities with all registered IDs, distinguishing the
21 existing contributions, the 13 bounded revisions among them and
the three additions. The earlier 21-locality comparison retains its
own subject.

- **CLM-002** — Each deliverable's contributor owns the content of its own locality through implementation and repairs. This deliverable owns that the set of localities exists, is formed by the Library's route and is checked together. It holds no second copy of any locality and has no authority to edit one centrally.
- **CLM-003** — `DEL-01-01` owns navigation. `DEL-02-01` owns maintenance, receipt of contributions, recovery and custody. `DEL-02-02` owns the earlier shared-reference repair and `DEL-02-03` the Program account. `DEL-03-01` owns scaffolding, locality checks and queries, `DEL-03-04` the verification routes and disclosure controls. `DEL-04-02` owns the formation basis and reflection, `DEL-04-03` a selected whole-undertaking comparison. `DEL-05-01` owns obtaining, consumer comparison and publication, `DEL-05-03` the earlier reduction and `DEL-05-04` the combined skill transition. `DEL-03-03` owns package comparison, `DEL-03-06` the executable definition and `DEL-06-04` the practice trials. `DEL-06-01` owns need and route guidance, `DEL-06-03` the reusable setup, scope and amendment methods. `DEL-08-01` owns teaching uses. Only the reconciliation invocations in OUT-001 belong here in shared files.
- **CLM-004** — Changes to commitments or acceptance criteria, risk acceptance, explicit holds, protected baselines, acceptance and release belong to the owner. Adoption, policy and release of a consuming product belong to that consumer.

Excluded here are a standing global audit, a central graph or register of
relationships, a routine reconciliation report, an approval step after
ordinary repair, and any monitoring service or automatic loop.

## Completion and Reliance Basis — Epistemology

- **REQ-001** — The method compares the affected definitions and relationships, warranted claims, described actions and governing values with the actual result and the uses it touches. It distinguishes missing behaviour, stale description, unavailable evidence and an unapplied decision, keeps the repair within the assignment, and exposes a consequential uncertainty instead of widening the commitment. Operating guidance and publications that describe a changed holding are reconciled with it, or name the earlier basis of the edition they retain. See LIB-05, LIB-07 and LIB-13. Trace a change from practice to instructions, definitions, tools, examples and actual uses, and trace a changed expression back to the practice.
- **REQ-002** — Reconciliation is carried in the pull request doing the work, before integration. The implementation owner returns the changed locations, checks, findings and open decisions; the integration owner checks that result and declarations agree. A scope is edited only where the thing being made, or its description within the six parts, materially changed; a commitment the result has not met stays as written; unchanged declarations stay unchanged. Historical identities, scoped adopted contracts, accepted evidence and accepted snapshots keep their original meaning; a new result does not rewrite them. The pull request is the change record: no separate assessment stage, receipt or report. See LIB-12, LIB-13 and the earlier A4.
- **REQ-003** — Compare OUT-003 with its founding allocation and OUT-006 with the selected register. In each, use project-setup, scope-of-work and dependency-extract with their tools. A locality needs a substantive contract from the accepted allocation and PRD before its consumer authors needs. Keep the implementation, tests and publications in their source locations. See SOW-0012 and LIB-12. For the current selection account explicitly for absent localities, unaffected contributions, new contracts and revised contracts.
- **REQ-004** — Needs are authored by the consumer after its scope exists, from that scope and its sources. Distinct conditions between the same endpoints, preliminary and final uses, reciprocal relationships and technical holds stay distinct. Suitability is judged from evidence; file presence, merge status and a structural pass do not establish it, and no supplier commitment is inferred from a need. An empty declaration alone settles nothing about necessary inputs. See SOW-0013 and LIB-12. For the current selection keep the trial inputs distinct from production dependencies and actual host evidence.
- **REQ-005** — The A3 contribution is an actual authorised action on accepted and set-up scope. A synthetic or labelled case, a discussion, or the formed structure alone does not count. Needs and the understood neighbourhood are revised when a finding warrants it; unaffected work continues while a condition is unresolved; one integration owner checks the related contributions. See SOW-0014 and the earlier R10 and A3.
- **REQ-006** — A claim about the method or an application of it is checked against the actual candidate, and missing evidence is reported as unverified. A revision of the method or of an invocation point is made through `skills/create-skill/SKILL.md` and reviewed under the text that preceded it. Apply the review and retention conditions of DEL-02-01/REQ-005. Proposed text cannot authorise itself. See LIB-13 and the earlier A5.
- **REQ-007** — This deliverable shall perform no act owned by another deliverable under CLM-002 and CLM-003. Leave navigation to `DEL-01-01`, maintenance and custody to `DEL-02-01`, the earlier repair to `DEL-02-02`, the Program account to `DEL-02-03`, locality tools to `DEL-03-01`, verification routes to `DEL-03-04`, formation and reflection to `DEL-04-02`, whole coverage to `DEL-04-03`, publication and compatibility to `DEL-05-01`, the reduction to `DEL-05-03`, skill transition integration to `DEL-05-04`, package comparison to `DEL-03-03`, the definition to `DEL-03-06`, practice trials to `DEL-06-04`, need guidance to `DEL-06-01`, setup methods to `DEL-06-03` and teaching to `DEL-08-01`. The method and its invocation points direct no edit of another contributor's locality outside the assignment.
- **REQ-008** — Neither the method nor an application of it changes a commitment, acceptance criterion, explicit hold, protected baseline or risk disposition, weakens one so that it appears satisfied, or declares or implies acceptance, adoption or release. Such a choice goes to its owner as a concrete choice with its consequence, and unaffected work continues. See CLM-004, LIB-10 and LIB-13.
- **REQ-009** — The method text, the changes an application makes and anything published with them hold no credentials, private consumer data or machine-specific private information. See LIB-11.
- **REQ-010** — Test the consequence as well as the correction. Follow a change of meaning, grounds, action or values into a second form or use. Check each actual edit and each authorised no-change case against the ruling, including the effect on the recipient. Before changing required behaviour, reconcile prior allocations, checks, retained callers, applicable recovery conditions and affected consumers. Apply LIB-10 at the change even without a release claim. Report reader failures. Only the v5.0.0 method change is exempt from the compatibility hold. For other changes hold unresolved incompatibilities for a supported path or coordinated adapter. Check decisions about authority, cost and use through every affected expression.

- **AC-001** — A contributor holding an assignment and a diff, starting from any invocation point in OUT-001, reaches the method and from its text can: identify the affected deliverables and holdings; compare their scopes, needs, pointers and descriptions with the result and its verification; distinguish missing behaviour, stale description, missing evidence and an unapplied decision; make the warranted edits in the same pull request; and bring a changed commitment or unresolved intent to its owner. Nothing on the route adds a stage, approval or record after ordinary repair. The reader can locate both the practice that changed and the callers of its other forms. Verify with VER-001.
- **AC-002** — In an actual change carried under the method, the pull request identifies its candidate and checks. Each affected holding, scope, need and code and check pointer agrees with the integrated result or states an unresolved condition and who decides it; guidance or a publication that describes the changed holding agrees with it or names its earlier basis. Commitments, criteria and holds are unchanged unless their owner decided otherwise, and no commitment is weakened to appear satisfied. Unchanged declarations are untouched, and historical identities and accepted evidence are unaltered. The change passes the credential scan and implies no acceptance, adoption or release. A no-edit conclusion gives its reason. Verify with VER-002.
- **AC-003** — Each of the seven localities in OUT-003 exists at the examined historical basis. Each scope passes the scope validator and the authored-locality check and, read against its decomposition card, states the goal, scope and objective references, outputs, boundaries, acceptance criteria and verification the card allocates. Each `deliverable.yaml` carries its id, name, needs, `code_paths` that name the code that is that deliverable's own, with any path shared with another deliverable split or reported, and check pointers that resolve. Verify with VER-003.
- **AC-004** — Each need declared in those localities states its input, use condition, trigger and source or unresolved binding in its provider's terms; distinct uses between the same endpoints are separate entries; no need makes a whole deliverable's completion its condition; the deliverables check reports no error. Verify with VER-004.
- **AC-005** — One actual authorised change on accepted and set-up scope shows, in its pull request and changed sources: the local goal traced to product objectives; the action chosen from evidence and a stated input or use condition; a finding that changed the route or understanding; the neighbouring uses that were examined; and what stayed held while other work continued. Verify with VER-005.
- **AC-006** — The method and its invocation points send every changed commitment, criterion, hold or risk choice to its owner, contain nothing allocated to a sibling deliverable, and pass the credential scan. Verify with VER-006.
- **AC-007** — Each selected successor ID occurs once with the registered parent, name, scope and objective references. Its authored locality and scope pass their distinct checks. Its goal, outputs, boundaries, criteria and verification carry the allocated work and examinations. Its code and check pointers resolve and represent the actual work, with shared responsibility distinguished. Every necessary input has a consumer declaration meeting REQ-004, including unresolved bindings. The declaration check reports no errors. Both declared orders in §8 have their direct needs. An omitted locality or reference remains a gap even if the files a validator found are all valid. Verify with VER-007.
- **AC-008** — An actual authorised correction can be followed from objective and finding through the integrated source to the affected caller or publication and its use. Every edit and authorised non-edit agrees with its ruling. The evidence shows what changed for the recipient, what still works, which uses remain held and why. Unverified effects stay explicit. A stale expression or a lost restriction in an unchanged caller is exposed and traced to the responsible owner. Verify with VER-008.

- **REQ-011** — Supply each method in OUT-001 as an independently selectable Agent Skill with one maintained `SKILL.md` and explicit `execution.json`. Retain its decisions, examples, method identity under LIB-07, supporting resources, verifiable prerequisites and effective limits under [LIB-14 and LIB-15](../../../docs/PRD.md#lib-14--find-and-develop-a-method).
- **AC-009** — The recipient can identify when to use each skill, its contribution, participants, enforceable limits, decisions left to them, evidence of prior use and related expressions. The comparison reaches consequences outside the edited files and distinguishes a finding from authority to change another contribution. Identify lost uses and withhold reliance on an unsafe selection. A successful format check alone is insufficient.

## Production and Verification Method — Praxeology

Choices that define the product:

- Reconciliation is done by the implementation owner in the implementation
  pull request. It is not handed to a later reviewer or a separate stage.
- Its extent is set by the assignment and the diff. It is not a corpus audit.
- A decision edits the text it governs, and the pull request records the
  change. Nothing is appended to a register.
- Localities are formed by the Library's own route, in order: project-setup,
  then scope-of-work for the contract, then dependency-extract for needs.
  Scope precedes needs.
- A question about whether the goal or framing still serves goes to the human
  and Agent 0 through DEL-04-02's reflective method. Reconciliation works
  under the commitments as they stand.

- **VER-001** — Judgment by a reader who did not write the method. Follow each invocation with a bounded assignment and diff through every act in AC-001, including a settled decision left unapplied. Check for added stages, records or approvals. For a revision compare with the preceding text and confirm `create-skill` was followed. For intended changes to agent behaviour try the revealing failure and an earlier success with a fresh agent without the author's conclusions. Follow a skill revision into a definition that still uses the preceding brief.
- **VER-002** — Judgment by the integration owner, who did not make the edits (reads the pull request, its diff and its checks against the affected text), with an executable check (the credential scan, which observes only the patterns it holds): For the selected change, list the scopes, needs and pointers the diff affects, using `python3 -m tools.deliverables --project . touches <ref>` and `impact <DEL-ID>` where they run, and the instructions, tools and publications that describe what changed, and compare each with the integrated result. Confirm that commitments, criteria and holds are unchanged unless their owner decided otherwise and none was weakened to match the result, that historical identities and accepted evidence are unaltered, that nothing in the pull request implies acceptance, adoption or release, and that source inspection, observed behaviour and unverified claims are told apart. Run `python3 tools/validation/validate_run_record_leaks.py --base <base> --head <head>` on the change and state what the scan does not cover.
- **VER-003** — Comparison with a named reference (the founding Group 3 cards and §8.1), executable check (authored identity and scope format) and judgment by the integration owner. For each of the seven, recover the authored fileset and scope validation results at the formation basis or run both checks on the corresponding historical locality. Read the scope against its card, resolve check pointers and compare code paths with sources and neighbours for shared ownership. Report any unavailable evidence separately.
- **VER-004** — Executable check (declaration errors and reported relationships) and judgment by the integration owner. At the formation basis run or recover the deliverables `check` and each `neighborhood` result. Compare actual input uses with the needs and each provider criterion. Judge suitability from the input evidence. State Git, HEAD and PyYAML basis and coverage limits.
- **VER-005** — Judgment by an examiner independent of the implementation owner. Read the earlier A3 case end to end in the pull request and changed sources for the objective, condition, grounds for action, finding, changed understanding or route, neighbouring uses, continued work and holds. Reject a labelled or synthetic case.
- **VER-006** — Judgment by an independent reviewer of each invocation and the method against CLM-003 and CLM-004, and executable check of changed public text with the credential scan in VER-002. Identify where each reserved decision goes and what the scan cannot establish.
- **VER-007** — Comparison with a named reference (the §9 selection, Deliverables.csv, ScopeLedger.csv and Allocation), executable check of structure and judgment by the integration owner. Compare expected IDs with directories, scopes, declarations and IDs actually read in both directions. For each run the authored fileset check, scope validation and `neighborhood`. Run deliverables `check` and the setup cross-check. Preserve the earlier comparison of 61 predecessor needs against their uses and authorized dispositions. Compare input conditions, content and pointers with the sources, including omissions, distinct triggers and holds. Trace DEL-03-03 to DEL-01-01 and DEL-03-04 to DEL-03-05 at the respective consumers even if the checker skips a pair. Phase hints supply no numeric order. Require separate independent amendment closure for actual consequences beyond the diff. Compare the complete register with the actual localities. Omit one in a disposable copy and check that the population comparison detects it independently of the structural result. Check every earlier need against its use or authorized disposition for the added and revised contracts.
- **VER-008** — Judgment by an independent reviewer against the actual ruling and candidate. For V4 trace the change both from the affected use and from the decision, checking every edit, omission, authorised non-edit and hold. Try two uses of one input, reciprocal needs, an unknown source and a technical hold against actual evidence. For V2 follow the returned order case into the tool, caller and teaching example. Retry the failure, a working order and prose with no order. In the [first integrated path](../../_Decomposition/PROJECT_DECOMP.md#the-first-integrated-path) swap the unread pair and check which pairs the recipient can identify when counts agree. For an affected Program claim check V7 attribution and standing. For Q2 check prior obligations, recovery and V6 evidence from each affected maintained reader or fixture on the exact candidate. Report missing comparisons as unverified. For V10 hold the caller unchanged while varying the method and follow the observed discrepancy back to its source.

- **VER-009** — Comparison with a named reference, the [Library 4.1.0 selection](../../../docs/PRD.md#lib-07--support-work-from-intent-through-change) and each method's identified working case. Use a bounded change with an unchanged caller and a justified decision to keep an earlier use. Distinguish an intended legacy refusal from a broken skill caller. For V8 select each skill in a clean extraction. Compare its origin, resources, external links, command bindings, eligible roles and effective limits with the identified control. Require refusal without fallback on missing support, a lost restriction or a legacy selection. For V10 vary a related expression and trace the consequence both ways. For changed conduct use V4 with a fresh agent on a failure and a prior success. Have the receiving practitioner judge any change in interpretation. Report each affected reader’s result or gap under DEL-05-01/REQ-002.

## Governing Values and Decisions — Axiology

- **AX-001** — Agreement serves the intended result. Better is fewer scope statements and needs found stale or contradicted by integrated work the next time they are read. That count may never be improved by weakening a commitment or criterion so that it matches what was built.
- **AX-002** — Reuse what is sound. Better is less reading and editing per change beyond what the change affects, and no new file where an existing one already carries the meaning. That economy may never leave an affected use unexamined or a known disagreement unstated.
- **AX-004** — Authority is specific to the claim. Better is fewer statements in a reconciliation return that claim more than the check behind them examined. That may never be gained by leaving a disagreement unstated, and a passing check never stands in for the owner's acceptance.

## Output and Evaluation Matrix

| Output | Objective refs | Requirement/claim refs | Acceptance refs | Verification refs | Evidence expectation |
|---|---|---|---|---|---|
| OUT-001 | OBJ-002, OBJ-003 | REQ-001, REQ-002, REQ-006 | AC-001 | VER-001 | What the route must cover comes from PRD R04's "Diagnose and reconcile" and "Assess connected change" rows and R11. Whether the text delivers it is judged by a reader who did not write it. |
| OUT-002 | OBJ-002, OBJ-003 | REQ-001, REQ-002, REQ-008, REQ-009, CLM-002, CLM-004 | AC-002 | VER-002 | What must not change comes from the commitments as accepted, and what must stay unaltered from PRD R11 and A4. What the descriptions must match comes from the change's own candidate and checks. Agreement is judged by the integration owner, who did not make the edits. The credential scan is the Library's own tool and covers only the patterns it holds. |
| OUT-003 | OBJ-002, OBJ-004 | REQ-003, CLM-002 | AC-003 | VER-003 | Founding cards and seven corresponding locality sources and checks, with each historical limitation retained. |
| OUT-004 | OBJ-004, OBJ-007 | REQ-004, CLM-002 | AC-004 | VER-004 | Founding declarations against actual uses and available inputs. Query results show only what was declared. |
| OUT-005 | OBJ-002, OBJ-003, OBJ-004 | REQ-005 | AC-005 | VER-005 | What the case must show comes from PRD A3. The case is an actual pull request, read by someone other than its implementation owner. |
| OUT-001 | OBJ-002, OBJ-003 | REQ-007, REQ-008, REQ-009, CLM-003, CLM-004 | AC-006 | VER-006 | Compare each route with §8 and standing authority. Inspect disclosure beyond the patterns scanned. |
| OUT-006 | OBJ-002, OBJ-004, OBJ-007 | REQ-003, REQ-004, CLM-002 | AC-007 | VER-007 | Account for every selected locality and actual input, including omissions, independently of checker coverage. Read orders against their distinct use conditions. |
| OUT-002 | OBJ-002, OBJ-003, OBJ-005, OBJ-008, OBJ-009 | REQ-001, REQ-002, REQ-004, REQ-008, REQ-010 | AC-008 | VER-008 | Compare the authorising decision and intended consequence with integrated behaviour and the dependent reading. Distinguish repaired, still held, unsupported and deliberately unchanged uses. |
| OUT-001 | OBJ-002, OBJ-007 | REQ-011 | AC-009 | VER-009 | A changed decision is followed to an untouched user and back to its source. |
