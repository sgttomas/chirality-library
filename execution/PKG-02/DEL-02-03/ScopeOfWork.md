---
schema: chirality-deliverable-sow/v1
deliverable_id: DEL-02-03
package_id: PKG-02
decomposition_basis: execution/_Decomposition/PROJECT_DECOMP.md
project_scope_refs: [SOW-0016, SOW-0036, SOW-0037, SOW-0038, SOW-0039, SOW-0075]
package_objective_refs: [OBJ-003, OBJ-005, OBJ-006, OBJ-008, OBJ-009]
---

# The Program and its relationships

## Purpose and Objective Traceability

A diagram shows one project using another's work. Can a reader tell who
proposed the exchange, who agreed to it and what anyone has observed?
The Library keeps an account that lets the reader contest the answer and
show where a different reading would change a decision.

The [allocation](../../_Decomposition/PROJECT_DECOMP.md#4-objectives-and-their-examinations)
assigns the examination of OBJ-009 to DEL-02-03. The
[PRD](../../../docs/PRD.md) supplies the cases.

| Scope item | What a reader can examine | Objectives | PRD |
|---|---|---|---|
| SOW-0016 | What a changed meaning does to the grounds, action and value at stake. | OBJ-003, OBJ-006 | LIB-02, LIB-05, LIB-13, V2, V4 |
| SOW-0036 | How experience can change the account of the Program. | OBJ-009 | LIB-02, LIB-06, V7 |
| SOW-0037 | What a component's owner undertook and what the cited revision shows. | OBJ-003, OBJ-009 | LIB-06, V7 |
| SOW-0038 | Who authored each reading and who may change each work. | OBJ-003, OBJ-009 | LIB-02, LIB-11, V7 |
| SOW-0039 | A case where rival readings would justify different actions. | OBJ-006 | LIB-02, V2, V7 |
| SOW-0075 | The lens methods, their historical inputs and open questions. | OBJ-005, OBJ-008 | LIB-08, V5, Q4 |

## Deliverable Definition — Ontology

An **account** expresses an author's understanding of the Program and
how its parts relate. A **possible composition** describes how parts
could work together. A **commitment** has an identifiable owner and terms.
An **observation** concerns a particular subject under stated conditions.
An example can suggest an exchange while leaving both parties free to
decline it.

- **OUT-001** — [System architecture](../../../docs/SYSTEM_ARCHITECTURE.md), [the Framework](../../../docs/thesis/CHIRALITY_FRAMEWORK.md) and [the thesis](../../../docs/thesis/README.md), including the chapters, glossary, examples and source qualifications that connect claims to their grounds. Serves SOW-0016 and SOW-0036 through SOW-0039.
- **OUT-002** — The attributed `semantic-matrix-build`, `lens-register` and `semantic-lensing` packages with their resources, semantic algebra, examples, prerequisites and questions for inquiry. The [semantic matrices study](../../../docs/research/semantic-matrices/README.md) examines those questions separately from the preserved packages. Serves SOW-0075.

- **CLM-001** — Authors and authorised custodians control their maintained works. Each project decides its own commitments, data access, operations, implementation, acceptance, release and adoption. People answer for their own commitments and professional judgments. The Library can revise its account without speaking for them.
- **CLM-002** — `DEL-02-02` protects the three-reference applicability case, including its particular thesis readings. `DEL-04-01` supplies bounded reconciliation, `DEL-04-02` the formation basis, reflective book and practice, and `DEL-08-01` the teaching uses. This deliverable owns new Program and architecture claims, including those in a shared chapter.
- **CLM-003** — `DEL-01-01` owns guide links and navigation, `DEL-03-01` semantic checks, `DEL-03-03` generation and selection, `DEL-03-05` coordinated withdrawal, `DEL-05-01` historical recovery and named-reader qualification, `DEL-05-03` the earlier reduction and `DEL-05-04` the skill transition. The lens content and the limits on interpreting it stay here.

## Completion and Reliance Basis — Epistemology

- **REQ-001** — Connect each consequential proposition to its author, source, circumstances, grounds, implications and a reason to reconsider it. When work challenges a boundary, follow the consequences through the affected accounts, including drawings and examples. Correct them under the applicable authority, identify a retained edition's basis or expose the conflict, its consequence and who can decide.
- **REQ-002** — Test a claim about another component against its owner's stated intentions and observations at the cited revision. Identify what each source can establish. Separate design, actual implementation, installation and use. Label a possible combination and qualify any missing or contradictory evidence. A component's availability alone cannot demonstrate an exchange.
- **REQ-003** — Preserve original editions, attribution and meaning. A rival interpretation leaves the author's text intact. Identify who may revise each account and obtain that authority for a maintained change. Use public or cleared evidence, or label a constructed example and its limits. Respect withheld contributions. Keep private evidence, project data and credentials out of the public text.
- **REQ-004** — Give competing readings a case in which they change what someone could justifiably do. Identify the grounds and limits of each reading, whose options change and what observation could distinguish them. An open question can stand with a practical way to investigate it.
- **REQ-005** — Under Q4 preserve all three packages together in `preserved/workflows/` with guide links, outside active discovery, direct active resolution and ordinary setup. Keep the supporting tools in place and the earlier setup recoverable at its historical edition. Explain the matrix builder's dependence on `_CONTEXT.md`, absent from current setup. Keep open both how to construct the matrices and whether a phrase at a given matrix, row and column changes what someone sees. A lens suggests a question and supplies no evidence for its answer.
- **REQ-006** — Before relocation under Q2, establish authority, affected uses, shared resources, historical standing and verified recovery. Compare the proposed route with the original sources and exercise affected named readers under LIB-10. Hold an incompatible change for a supported path or coordinated adapter. Preserve the freeze on App v3 and Runtime.
- **REQ-007** — This deliverable shall perform no act owned by another deliverable. Leave the earlier applicability comparison to `DEL-02-02`, bounded reconciliation to `DEL-04-01`, formation and reflective practice to `DEL-04-02` and course design to `DEL-08-01` (CLM-002). Leave navigation to `DEL-01-01`, semantic tooling to `DEL-03-01`, selection software to `DEL-03-03`, withdrawal to `DEL-03-05`, edition recovery and compatibility qualification to `DEL-05-01`, integration of the earlier reduction to `DEL-05-03` and the skill transition to `DEL-05-04` (CLM-003).

- **AC-001** — A reader can follow a consequential proposition across the affected works and identify its grounds, intended use, practical effects and what would warrant redrawing the boundary. Each affected rendering agrees for its use, names its earlier basis or exposes a consequential disagreement for decision. Verify with VER-001.
- **AC-002** — In V7 a reader distinguishes the author's proposition, another project's actual commitment, observed behaviour and a possible future use. The reader detects a promise unsupported by the component's own terms or the cited evidence and limits reliance accordingly. Verify with VER-002.
- **AC-003** — Given an alternative reading, a reader attributes both accounts, identifies who can change each and detects any loss of meaning, unauthorised revision or disclosure. The original remains recoverable and an unaccepted proposal leaves it intact. Verify with VER-003.
- **AC-004** — A reader can explain how two readings change the next decision for a named participant and what evidence would help decide between them. A remaining disagreement has a way forward without imposing a commitment on another party. Verify with VER-004.
- **AC-005** — A reader following the guides can recover the three complete, attributed lens packages, algebra, examples, tools and earlier setup, and explain the missing input and open questions. None appears as a current setup step or resolves as an active method. Any incompatible change remains held as REQ-006 requires. Verify with VER-005.

## Production and Verification Method — Praxeology

Begin with one proposition. For example, follow the proposed exchange in
[the schedule example](../../../docs/SYSTEM_ARCHITECTURE.md#one-possible-composition).
Try treating a need for an earlier input as a promise to deliver it.
Ask what the planner can now offer and whose agreement is missing.
In the [worked fee comparison](../../../docs/thesis/WORKED_EXAMPLE.md),
change one discipline's rate and withhold the allocation of hours. What
can the estimator still defend from the totals alone?
Follow each consequential difference back to the passages it affects.
Keep the correction with the source that can make it.

- **VER-001** — Judgment by an independent reader comparing the proposition with the affected architecture, Framework and thesis sources. Trace a change from the original grounds through action and value to each related passage, diagram and citation. Check the author's authority and the limits in CLM-002. Look for omitted uses, including the distinction between the Library's accepted software design and actual setup in thesis §4.3.6 and the glossary.
- **VER-002** — Comparison with a named reference (the selected component's own requirements and identified source or observed operation cited by the architecture) and judgment by a new reader. Try the Library to App to Engine example against the cited App intentions, dependency and Engine sources. Include a plausible unsupported promise. Ask which party undertook what and what the revision actually demonstrates. Keep unavailable behaviour unverified.
- **VER-003** — Comparison with a named reference (the original attributed edition and authorised change) and judgment by an independent reviewer, with an executable check for credential patterns. Offer a rival account alongside the original. Check attribution, meaning, change rights, recoverability, public citations and clearance, including a case with evidence withheld. Run the credential scan on the candidate and inspect disclosures beyond its coverage.
- **VER-004** — Judgment by a reader outside the original exchange. Try both interpretations on the same case. Identify who could act or decline, the consequence for someone else and a discriminating observation. Check the proposed next step against each participant's actual authority.
- **VER-005** — Comparison with a named reference (the three LIB-08 packages at the reviewed catalog's revision and the earlier setup edition), executable check of active selection and judgment by an independent reader. Compare each original inventory, resource, algebra rule, example and attribution with the proposed and assembled holdings. Follow guide links and recover the old setup. Check tools in place, retained callers, affected readers and holds. Try each lens in discovery and direct resolution, including without an index. Ask the reader what is missing for current execution and what remains a research question.

## Governing Values and Decisions — Axiology

- **AX-001** — Prefer a shorter path from a claim to the observation that could overturn it. Preserve the author's meaning, the identity of the source and the limits on disclosure.
- **AX-002** — Prefer fewer assumptions between projects. Never gain simplicity by concealing a dependency, erasing a contrary reading or promising someone else's work.

## Output and Evaluation Matrix

| Output | Objective refs | Requirement/claim refs | Acceptance refs | Verification refs | Evidence expectation |
|---|---|---|---|---|---|
| OUT-001 | SOW-0016, SOW-0036, OBJ-003, OBJ-006, OBJ-009 | REQ-001, REQ-007, CLM-002 | AC-001 | VER-001 | Compare the same proposition across sources and show where a challenge would change a reading, an action or the question. |
| OUT-001 | SOW-0037, OBJ-003, OBJ-009 | REQ-002, CLM-001 | AC-002 | VER-002 | Compare the reader's classification with the component's own terms and the evidence at the revision cited. A design cannot prove operation. |
| OUT-001 | SOW-0038, OBJ-003, OBJ-009 | REQ-003, CLM-001 | AC-003 | VER-003 | Compare both accounts with the attributed original, revision authority and the material cleared for public use. |
| OUT-001 | SOW-0039, OBJ-006 | REQ-004, CLM-001 | AC-004 | VER-004 | Trace different decisions to the competing premises and identify the evidence still needed. |
| OUT-002 | SOW-0075, OBJ-005, OBJ-008 | REQ-005, REQ-006, REQ-007, CLM-003 | AC-005 | VER-005 | Compare the full historical selection with what remains retrievable, what active readers reject, affected consumer results and the reader's account of the limits. |
