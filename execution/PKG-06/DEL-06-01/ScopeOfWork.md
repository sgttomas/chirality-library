---
schema: chirality-deliverable-sow/v1
deliverable_id: DEL-06-01
package_id: PKG-06
decomposition_basis: execution/_Decomposition/PROJECT_DECOMP.md
project_scope_refs: [SOW-0013, SOW-0014, SOW-0052, SOW-0053, SOW-0054, SOW-0081]
package_objective_refs: [OBJ-002, OBJ-004, OBJ-007]
---

# Defining work from evidence

## Purpose and Objective Traceability

Can we compare designs using a preliminary range while a confirmed value
is still required to issue the design? The recipient should be able to
decide from the work and its sources, then reconsider when one changes.
The [decomposition](../../_Decomposition/PROJECT_DECOMP.md#examination-and-integrated-path)
assigns the examination of OBJ-004 to this contribution. Recognizing
where reliance must stop also serves OBJ-007. The
[PRD](../../../docs/PRD.md) gives the work and software routes in LIB-07,
the capabilities to keep in LIB-08 and the test of local judgment in
LIB-12 and V4.

[SOW-0081](../../_Decomposition/ScopeLedger.csv) serves OBJ-002 and OBJ-007.
A person can reopen any one of the six methods and check its basis
without reconstructing the conversation that produced it.

## Deliverable Definition — Ontology

- **OUT-001** — [define-work](../../../skills/define-work/SKILL.md) and its examples of a sufficient brief and changed inputs (SOW-0053). Include the skill for turning an inquiry into a brief.
- **OUT-002** — [prepare-sources-and-dbm](../../../skills/prepare-sources-and-dbm/SKILL.md) for a working Design Basis Memorandum (SOW-0054). Include the skill and the source and gap examples it uses.
- **OUT-003** — [software-prd](../../../skills/software-prd/SKILL.md) and [reverse-engineer-software](../../../skills/reverse-engineer-software/SKILL.md), with their sources, examples, independent examination and common handoff to software decomposition (SOW-0052). Offer the two routes as distinct skills.
- **OUT-004** — [dependency-extract](../../../skills/dependency-extract/SKILL.md), its guidance for a consumer declaring a need and the interpretation of needs in the [query guide](../../../tools/deliverables/README.md) (SOW-0013, SOW-0053). Include the skill for authoring a consumer need.
- **OUT-005** — [construct-local-work-graph](../../../skills/construct-local-work-graph/SKILL.md) and its optional derived view for choosing and revising a route (SOW-0014, SOW-0053). Include the skill for planning from those needs.

The Library supplies methods. The project owns its brief, memorandum,
product intent, declarations and decisions. In the query guide and
dependency tool instructions DEL-03-01 owns command behaviour, formats
and reporting. This contribution explains what a reader can infer from
them. DEL-06-03 calls the methods from setup and DEL-04-01 examines
their application in Library changes.

## Completion and Reliance Basis — Epistemology

- **REQ-001** — Define only what the contributor and receiver need to agree on purpose, authority, inputs, result, integration and examination. A definition alone commissions no work.
- **AC-001** — A contributor can take up a sufficient short brief unchanged, identify the check and return route, and refer a conflict without inventing a project or stopping independent work.
- **REQ-002** — Trace a working basis to the sources and decisions applicable to its use. Preserve their identity, cases and units, expose gaps and follow changed meaning through related claims.
- **AC-002** — A practitioner can prepare and revise a memorandum from available evidence, account for each applicable requirement and support each material claim or qualify its use. Planning can proceed with a stated gap without implying engineering approval or requiring publication tools.
- **REQ-003** — Distinguish new intent from lessons recovered from an existing product. Separate observations, inherited obligations, proposals and the human's choices.
- **AC-003** — Both routes to a PRD yield an identifiable candidate examined independently before acceptance. Decomposition can recover exactly the accepted text, decision, portions, constraints, exclusions and open work. A reference account, unexamined revision or observed feature alone carries no acceptance.
- **REQ-004** — After scope exists, state each need in the consumer's `deliverable.yaml` by source, input, intended use, condition and trigger. Check the condition against the supplier's scope. Preserve distinct uses, reciprocal needs, unknown sources and technical holds. A need creates no supplier promise.
- **AC-004** — A reader can trace each case from scope and sources to the declaration and back, identify any unsupported supplier assumption and keep an unknown binding explicit. A repeated refresh preserves unchanged needs even when met.
- **REQ-005** — Derive only the relevant relationships on demand. Judge each use from the actual input and the coverage of the evidence. Reconsider the route as evidence changes and recheck affected uses at integration.
- **AC-005** — Without a separate dependency audit or a complete graph, a recipient can identify which comparisons ran, justify proceeding on one use while holding another and revise the plan. A cycle, a non-gating link or a clean query settles neither decision.

- **REQ-006** — Supply each method in OUT-001, OUT-002, OUT-003, OUT-004, OUT-005 as an independently selectable Agent Skill with one maintained `SKILL.md` and explicit `execution.json`. Retain its decisions, examples, method identity under LIB-07, supporting resources, verifiable prerequisites and effective limits under [LIB-14 and LIB-15](../../../docs/PRD.md#lib-14--find-and-develop-a-method).
- **AC-006** — The recipient can identify when to use each skill, its contribution, participants, enforceable limits, decisions left to them, evidence of prior use and related expressions. Each of the six routes retains its source limits, human choices and conditions for acting. Identify lost uses and withhold reliance on an unsafe selection. A successful format check alone is insufficient.

## Production and Verification Method — Praxeology

Try the selected route with its resources. For a change to agent behaviour,
use the preceding instructions to examine the revision. Give a fresh agent
the disputed case and one that worked, without the author's conclusions.
Compare the decisions and their grounds under both versions.

- **VER-001** — Judgment by an independent reviewer of the recipient's assignment and assurance question from the short parser brief in the [walkthroughs](../../../skills/define-work/resources/walkthroughs.md), then with a conflicting interface requirement.
- **VER-002** — Comparison with a named reference, the selected source packet and its amended case, in both directions through the saved memorandum, plus judgment by an independent technical reviewer of affected tables, assumptions and remaining limits without the retiring publication route.
- **VER-003** — Judgment by an independent reviewer of a new purpose and a successor with a discrepancy between stated and observed behaviour. Trace each complete candidate and its independent examination to the owner's decision and the basis received by software decomposition. Try excluding one proposed feature.
- **VER-004** — Comparison with a named reference, the receiving scope and source evidence for the V4 trial. Follow two uses of one input, a reciprocal need, an unknown source and a technical hold through authoring, refresh and a bounded query. Compare each known supplier's commitments with the condition in its own product terms.
- **VER-005** — Judgment by the receiving practitioner on the [first integrated path](../../_Decomposition/PROJECT_DECOMP.md#the-first-integrated-path). With `audit-dep-closure` absent, compare intended pairs with those visible through the caller for a complete order, a missing last need, an unread order and prose with none. Swap which pair is unread while the counts match. Apply the V4 cases, change the evidence and trace both decisions through integration.

- **VER-006** — Comparison with a named reference under DEL-05-01/REQ-002. When changing the methods or resources for defining work or interpreting a need, identify affected named consumers from actual uses, even without a selected release claim. An independent examiner runs each affected consumer's maintained reader or fixtures at an identified revision against the exact candidate. Report reader failures and unverified coverage. Except for the v5.0.0 method change, hold unresolved or incompatible changes until a supported path or coordinated adapter exists.

- **VER-007** — Comparison with a named reference, the [Library 4.1.0 selection](../../../docs/PRD.md#lib-07--support-work-from-intent-through-change) and each method's identified working case. Try a short brief, a memorandum with a disputed input, new software intent, a successor inquiry, a need with two uses and a route with a technical hold. For V8 select each skill in a clean extraction. Compare its origin, resources, external links, command bindings, eligible roles and effective limits with the identified control. Require refusal without fallback on missing support, a lost restriction or a legacy selection. For V10 vary a related expression and trace the consequence both ways. For changed conduct use V4 with a fresh agent on a failure and a prior success. Have the receiving practitioner judge any change in interpretation.

## Governing Values and Decisions — Axiology

- **AX-001** — Prefer fewer records and fewer activities waiting on unrelated inputs. Preserve the grounds for each decision, the recipient's discretion and every technical hold even when a shorter route is available.

## Output and Evaluation Matrix

| Output | Objective refs | Requirement/claim refs | Acceptance refs | Verification refs | Evidence expectation |
|---|---|---|---|---|---|
| OUT-001 | OBJ-004, OBJ-007 | REQ-001 | AC-001 | VER-001, VER-006 | The original brief suffices until the conflict changes a specific use. |
| OUT-002 | OBJ-007 | REQ-002 | AC-002 | VER-002, VER-006 | Source coverage, revised claims and an explicit limit on reliance. |
| OUT-003 | OBJ-004, OBJ-007 | REQ-003 | AC-003 | VER-003, VER-006 | Two independently examined bases with decisions bound to the content passed on. |
| OUT-004 | OBJ-004, OBJ-007 | REQ-004 | AC-004 | VER-004, VER-006 | Separate conditions survive refresh and remain attributable to their consumers. |
| OUT-005 | OBJ-004 | REQ-005 | AC-005 | VER-005, VER-006 | The actual comparisons and input quality explain what changed, what continued and what waited. |
| OUT-001 | OBJ-002, OBJ-007 | REQ-006 | AC-006 | VER-007, VER-006 | A sufficient brief remains usable when an input changes. |
| OUT-002 | OBJ-002, OBJ-007 | REQ-006 | AC-006 | VER-007, VER-006 | The memorandum distinguishes an assumption from a supplied fact. |
| OUT-003 | OBJ-002, OBJ-007 | REQ-006 | AC-006 | VER-007, VER-006 | Both PRD routes preserve independent examination, decision and handoff. |
| OUT-004 | OBJ-002, OBJ-007 | REQ-006 | AC-006 | VER-007, VER-006 | The consumer can distinguish a preliminary use from a later requirement. |
| OUT-005 | OBJ-002, OBJ-007 | REQ-006 | AC-006 | VER-007, VER-006 | A held action stays held while independent work can proceed. |
