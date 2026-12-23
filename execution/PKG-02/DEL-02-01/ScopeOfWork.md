---
schema: chirality-deliverable-sow/v1
deliverable_id: DEL-02-01
package_id: PKG-02
decomposition_basis: execution/_Decomposition/PROJECT_DECOMP.md
project_scope_refs: [SOW-0004, SOW-0005, SOW-0008, SOW-0010, SOW-0017, SOW-0018, SOW-0021, SOW-0045, SOW-0046, SOW-0051, SOW-0080, SOW-0081]
package_objective_refs: [OBJ-002, OBJ-003, OBJ-004, OBJ-005, OBJ-007, OBJ-008]
---

# Maintaining a holding

## Purpose and Objective Traceability

A maintainer can take a contribution from its source through review and
integration, including a revision to the method used to do that work.
After interruption, another authorised maintainer can tell what is safe
to do next from the work and its review.

[The allocation](../../_Decomposition/PROJECT_DECOMP.md#8-deliverables-and-formation-obligations)
gives DEL-02-01 the shared roles, maintenance rules and method of writing
a reusable practice for others to try. The [PRD](../../../docs/PRD.md) defines the LIB and V
references. R and A references and earlier numbered PRD sections retain
the [predecessor's meaning](../../../docs/PRD.md#7-passage-to-the-successor),
including the eight maintenance operations in R04.

| Scope item | What this deliverable supplies | Objectives | PRD |
|---|---|---|---|
| SOW-0004 | Receive, add or revise a holding under an identified authority. | OBJ-002, OBJ-008 | LIB-04, LIB-13, V4 |
| SOW-0005 | Check affected uses, authority and applicable recovery conditions before a move or retirement. | OBJ-002, OBJ-005 | LIB-10, V5, Q2, Q5 |
| SOW-0008 | Review and integrate identified work under one integration owner. | OBJ-002, OBJ-004 | LIB-12, LIB-13, V4 |
| SOW-0010 | Examine replacements under the preceding instructions and apply the retention conditions of LIB-13. | OBJ-002, OBJ-008 | LIB-13, V4 |
| SOW-0017 | Test the actual candidate and distinguish content, behaviour and compatibility. | OBJ-002, OBJ-003, OBJ-005 | LIB-10, LIB-13, V4, V6 |
| SOW-0018 | Recover the usable result, authority, checks, open choices and next action. | OBJ-002, OBJ-004 | LIB-13, V5 |
| SOW-0021 | Establish custody, actual enforcement and conditions for release or recovery. | OBJ-002, OBJ-005 | LIB-13, V5 |
| SOW-0045 | Examine a returned correction, counterexample or new use at its source. | OBJ-003, OBJ-008 | LIB-04, LIB-05, V2 |
| SOW-0046 | Compare a proposed practice with its predecessor on a failure and a working case. | OBJ-002, OBJ-008 | LIB-05, LIB-13, V2, V4 |
| SOW-0051 | Use the roles, resources and effective limits of the 21 earlier methods as comparison cases. | OBJ-002, OBJ-007 | LIB-07, LIB-08, V1, V5, V8, Q5 |
| SOW-0080 | Let authors inspect a private draft, choose where to offer it and decide separately on coordination. | OBJ-007, OBJ-008 | LIB-04, LIB-07, LIB-09, LIB-14 to LIB-16, V1, V2, V8, V10 |

[SOW-0081](../../_Decomposition/ScopeLedger.csv) serves OBJ-002 and OBJ-007.
An author can carry a method into a skill while keeping selection,
registration and commissioning a program separate.

## Deliverable Definition — Ontology

A **holding** is anything the Library maintains: an instruction, a tool, a
publication, reference material or an execution text such as a scope. The
**maintenance means** are the holdings used to maintain the others: the entry,
the roles, the methods, the tools and the execution texts.

The **selected basis** is the identified text or revision that actually
governs a use or a review. A proposed replacement is not the selected basis
until it is verified and adopted.

The **guidance** is a connected set of instructions held where a maintainer
already reads them. A skill packages a reusable practice. Earlier editions
call that readable method a workflow. Executable coordination is a
separate choice for a specified host and undertaking.

A **maintenance case** is an actual authorised change with its review record.
A **recovery case** is real retained work or a case constructed for the
purpose and labelled as such.

**Custody** is an exceptional reservation of one identified item for one
operation by one holder. It is not a general lock, and readers keep the last
checked-in material while it lasts.

Integration, publication, examination and adoption are different acts; the
guidance covers integration.

- **OUT-001** — Standing guidance in `AGENTS.md` on roles, contributions, changes, recovery, review, verification, the Git grant and integration. The [contributor guide](../../../README.md#develop-and-contribute) covers intake, records and cleanup, which whoever did the work completes [before finishing](../../../AGENTS.md#before-you-finish). The [verification guide](../../../tools/validation/README.md#verifying-a-library-change) gives the rules for this repository. [Independent review](../../../skills/conduct-independent-review/SKILL.md) supplies a reusable examination method. The shared role texts and `agents/registry.json` give the responsibilities and limits for each role. `skills/create-skill/` and `skills/SKILL_TEMPLATE.md` help authors write and revise reusable methods. `docs/document-metadata.md` and its schema describe maintained documents. `skills/create-workflow/` guides the design and authoring of T3 Code Workflows. Serves SOW-0004, SOW-0005, SOW-0008, SOW-0010, SOW-0017, SOW-0051, SOW-0080 and SOW-0081.
- **OUT-002** — An actual authorised change to an instruction or tool carried through preparation, verification, review and integration under OUT-001. Also show a revision of a maintenance instruction, entry or supporting tool under its preceding text. One change can be both. Include the examination of a returned case and a comparison of practice. Serves SOW-0004, SOW-0008, SOW-0010, SOW-0017, SOW-0045 and SOW-0046.
- **OUT-003** — Recovery and exceptional-custody guidance in [the entry](../../../AGENTS.md#holding-changes-and-recovery) and [recovery guidance](../../../README.md#recovery-and-cleanup), and its use: real retained work or a labelled recovery case continued from its locality and review record; and, where custody applies, a real or labelled interrupted-custody case that exercises release or recovery and shows what the mechanism does not enforce. Serves SOW-0018, SOW-0021.

An existing checked holding can supply part or all of an output. A shown gap
is repaired at the home that owns it.

Boundary:

- **CLM-001** — `DEL-04-01` owns bounded reconciliation, diagnosis and assessment of connected changes, including the entry’s reconciliation rule and method pointer. `DEL-04-02` owns reflection with the owner, including the reflective passages of `AGENT_HELP_HUMAN.md`. `DEL-06-03` owns the reusable setup, scope authoring, amendment and independent closure methods. This guidance invokes them and governs how to revise a method itself.
- **CLM-002** — `DEL-01-01` owns navigation and catalog choices. `DEL-02-02` owns the historical applicability case. `DEL-03-01` supplies locality, scope and query tools and usage. `DEL-03-03` owns the role and package metadata contracts, validators, index generation and resolution. `DEL-03-04` supplies verification and disclosure checks. `DEL-05-01` owns obtaining, version choice, update inspection, named-consumer compatibility and publication preparation. Agent 0 combines overlapping changes once. `DEL-03-03` also owns the package comparison operation. `DEL-03-06` supplies the optional definition. `DEL-05-04` integrates the conversion and `DEL-06-04` owns practice trials.
- **CLM-003** — Changes to commitments or acceptance criteria, explicit holds, risk acceptance, acceptance of a result, release, a protected baseline, reactivation of frozen App v3 or Runtime work, and any further archival removal belong to the owner. A consuming product's development, policy, data, adoption and release belong to that consumer. Interrupted custody is resolved by the authorised maintainer of the reserved operation. The frozen campaign brief `tools/pdf2md/PILOT_ORCHESTRATOR_BRIEF.md` keeps its bytes unchanged, and a successor brief is made only with the owner's authorisation.

This guidance excludes a workflow per operation, a general change or
Git checklist, a case register, routine receipts or recovery logs, a
central inventory and a lock service. The optional amendment inquiry
remains separate from routine repository changes.

## Completion and Reliance Basis — Epistemology

- **REQ-001** — For a new or revised holding, establish purpose, scope, destination, relevant existing material, source identity, authority and checks. Before organising, moving or retiring it, identify references and consumers, including callers outside the edited paths, the replacement or historical standing, and the decision and removal authority. Verify recovery before a move or retirement except for the v5.0.0 method change under Q5. That change ends the earlier method routes without preservation, recovery or aliases. Review and integrate under one owner with proportionate scrutiny, findings, the actual checked revision, updates to the owning text and the repository procedure. Connect applicable methods without requiring a workflow per operation. Identify whether the intended result is guidance, a discoverable skill or a proposal for executable coordination before saving it.
- **REQ-002** — For diagnosis, reconciliation and connected-change assessment invoke `bounded-reconciliation`. For publication preparation and update inspection follow the consumer route in `README.md`. Use the scope and amendment methods in CLM-001 for those changes. All eight R04 operations remain reachable without duplicating a procedure or adding an assessment stage.
- **REQ-003** — Where the guidance directs a command, the command exists and the guidance agrees with that tool's usage instructions on inputs, dependencies, outputs, write effects, failure behaviour and limits. It states an unavailable capability and the permitted fallback. It assumes no file-only query interface, namespace adapter, enforced lock, scheduling or external delivery. A reusable repair found while carrying a change is made in the material that owns the procedure. Source: SOW-0004, SOW-0010, SOW-0017; PRD R05, R06, R17.
- **REQ-004** — Verify the actual candidate. Inspect or exercise routine reversible changes and run a focused check for ordinary implementation. For every high-consequence effect under [standing verification](../../../AGENTS.md#verification-and-authority) and LIB-13, require focused regressions and a separate agent's independent scrutiny, including its own decisive comparison at the reviewed commit. This includes numerical meaning, persistence, destructive operations, permissions, role meaning, disclosure, publication and consumer interfaces. Apply LIB-10 whenever changed material reaches a named reader, even without a release claim. Keep content, behaviour and compatibility evidence distinct. Reuse applicable passes, mark missing evidence unverified and never change an expected result merely to silence a failure. Neither a count nor a merge establishes completion.
- **REQ-005** — A change to the entry, a role, a method, a tool or an execution instruction is reviewed under the text that preceded it. Both the changed holding and the means used to change it are verified. For the v5.0.0 method change use the identified prior revision as examination evidence only. Otherwise keep the preceding text usable and recoverable through verification and authorised adoption. Proposed text does not authorise itself and does not redefine the basis of its own review. Source: SOW-0010; PRD R06, A5.
- **REQ-006** — Recovery establishes the source basis, the usable result, the checks, the open conditions, the next needed action and the current authority from the owning locality and the actual review record. Establish the effect of any uncertain operation before retrying. Use the work and its review without a separate recovery note under the standing instructions. A past record gives no authority to restart work and creates no standing backlog. Source: SOW-0018; PRD R12, A8.
- **REQ-007** — Custody names the holder, the affected item, the reserved operation, the existing mechanism in use, the release and recovery conditions and what the mechanism does not enforce. Readers keep the last checked-in material. Interrupted custody is resolved by the authorised maintainer of the reserved operation; elapsed time or silence gives no right to discard work. A mechanism is described as enforcing exclusion only after that enforcement has been exercised, and an operation that needs enforced exclusion is held until it has. Source: SOW-0021; PRD R14, A8.
- **REQ-008** — This deliverable shall perform no act owned by another deliverable. It invokes reconciliation and diagnosis (`DEL-04-01`), reflection (`DEL-04-02`) and scope and amendment guidance (`DEL-06-03`) without defining those methods (CLM-001). It leaves navigation to `DEL-01-01`, historical clarification to `DEL-02-02`, tool implementation and usage to `DEL-03-01`, `DEL-03-03` and `DEL-03-04` in their respective fields, and consumer guidance, compatibility and publication to `DEL-05-01` (CLM-002). Return a gap to its owner. Keep comparison software with `DEL-03-03`, the executable definition with `DEL-03-06`, transition integration with `DEL-05-04` and trials with `DEL-06-04` under CLM-002.
- **REQ-009** — The guidance sends each choice in CLM-003 to the party CLM-003 names and grants none of them. It directs no archival removal and no new tool or companion without the owner's specific decision. Its text and anything published with a case hold no credentials, private knowledge or consumer operational data. Source: PRD §2.3, §5, R17.

- **REQ-010** — Shared role texts, standing instructions and registry values agree on purpose, direct entry, delegation, method eligibility and boundaries. HELP_HUMAN holds the whole with the owner, HELPS_HUMANS helps design, WORKING_ITEMS owns implementation and TASK takes a bounded assignment. INTERLOCUTOR gives opt-in advice to Agent 0 outside review. Neither Type 2 role delegates. Preserve the human's reserved choices, one integration owner and independent review. Assignments come from briefs and role selection grants no host permissions. Recognition by description grants no additional tool, role, assignment or delegation right.
- **REQ-011** — Let authors develop, inspect and revise a complete proposal before choosing where to register it. Keep drafts outside discovery. Identify the canonical `SKILL.md`, eligible roles and limits in `execution.json` and required resources. Separate reusable decisions, inputs, checks and recovery from local facts and grants. Preserve authorship and selected origin. Apply the human review and registration route in `create-skill`. Let a person inspect the complete package, ascertain which clients could discover it and decline or retain a private variation before registration. Keep received code outside loaders. Never translate a restriction into a tool pre-approval. Distinguish the document format from the Agent Skills requirement for string keys and values in metadata. The adopting project records reconciliation outside skill metadata.
- **REQ-012** — A contributor can keep work local or return a cleared correction, new use or counterexample. Establish its basis, recipient, rights, affected uses and checks. Obtain the required Library content approval before integration. Examine alternatives at the source with the responsible maintainer. Preserve the exposing case and compare any proposed change in practice with the earlier method on both that failure and a case that worked. A claim of changed agent behaviour needs a fresh agent without the author's conclusions. A claim of improvement needs subsequent use. The contributor may decline publication, continued maintenance or adoption. A case need not fit a category to be offered. Acceptance of a contribution and adoption by another project are separate.

- **AC-001** — A maintainer starting from a bounded brief can find and follow guidance for each of the eight R04 operations. For the five this deliverable owns, the guidance states what REQ-001, REQ-004, REQ-005, REQ-006 and REQ-007 require. For the other three, it leads to the owning deliverable's method without restating it. Every command the guidance directs exists and is described as that tool's usage instructions describe it, and each unavailable capability has a stated fallback. Verify with VER-001.
- **AC-002** — For one actual authorised change to an instruction or a tool, the pull request and its sources show the preparation, the checks, the review and the integration at an identified checked revision, each using the guidance in OUT-001. Any reusable procedure the change needed is present in the Library material that owns it. A claim the record does not support is stated as unverified. Verify with VER-002.
- **AC-003** — For one revision of a maintenance instruction, the entry or a supporting tool, the review was made under the identified text that preceded it; both the resulting holding and the means used to change it were checked; the preceding text is identified for examination and recoverable where REQ-005 requires it; and the adoption names who adopted it and under what authority. Verify with VER-003.
- **AC-004** — In the selected change, the checks match the consequence class REQ-004 assigns it. Content, behaviour and interface claims each rest on evidence of their own kind. Every high-consequence effect has focused regressions and a separate agent's decisive comparison. Each affected named interface has the required comparison or an explicit gap. Report which earlier readers fail on the v5.0.0 method change and what their users lose. Only that change is exempt from the compatibility hold. For every other change, including future releases, hold unresolved or incompatible changes until a supported path or coordinated adapter exists. No claim rests on a passing structural check or on the merge. Verify with VER-004.
- **AC-005** — Another authorised maintainer continues real retained work or a labelled recovery case from its locality and review record alone. The effect of an uncertain operation is established before retry. The continuation establishes the source basis, the usable result, the checks, the open conditions, the next action and the current authority. It revives no frozen work and no historical backlog, and it needs no routine receipt. Verify with VER-005.
- **AC-006** — Where custody applies, a real or labelled interrupted-custody case identifies the holder, item, reserved operation and mechanism. Release or recovery by the authorised maintainer is exercised. What the mechanism does not enforce is shown by observation. Readers' access to the checked-in material is unchanged throughout. Nothing is discarded because time passed. Verify with VER-006.
- **AC-007** — The guidance and the cases contain none of the acts REQ-008 excludes, make no named-compatibility or publication claim of their own, send every choice in CLM-003 to its owner, direct no removal or new tooling the owner has not decided, and pass the credential scan. Verify with VER-007.

- **AC-008** — A reader can match every shared role to its registry entry and identify who can start, advise, delegate, act, review and integrate under the brief. No role or method widens the authority given. The same limits hold when an agent discovers guidance during other work. Verify with VER-008.
- **AC-009** — An author can turn a useful practice into a draft, inspect it and revise it before deciding where to keep it. A registered copy matches the accepted files, resources and origin. Reuse carries no prior assignment. The author can tell which clients can discover each copy, reject the draft without changing the original and separately decide whether coordination merits a program. A skill that grants tool pre-approval cannot be registered as an approved copy. The guidance and schema distinguish the optional `metadata.upstream` object in a project document from string metadata in an Agent Skill. An author can distinguish source attribution from a consumer’s record of reconciliation. Verify with VER-009.
- **AC-010** — A maintainer can examine a returned case, explain the decision to keep or change the method and follow a warranted repair to its source. The comparison shows what the revision enables and what it may have broken, with the limits on any claim of benefit. A proposal outside the catalog can receive a supported disposition without requiring publication. Verify with VER-010.

- **REQ-013** — Supply each method in OUT-001 as an independently selectable Agent Skill with one maintained `SKILL.md` and explicit `execution.json`. Retain its decisions, examples, method identity under LIB-07, supporting resources, verifiable prerequisites and effective limits under [LIB-14 and LIB-15](../../../docs/PRD.md#lib-14--find-and-develop-a-method).
- **AC-011** — The recipient can identify when to use each skill, its contribution, participants, enforceable limits, decisions left to them, evidence of prior use and related expressions. Private drafts stay outside discovery and loaders. A converted skill grants no tool pre-approval. Registration preserves the intended copy and initiates no executable coordination. Identify lost uses and withhold reliance on an unsafe selection. A successful format check alone is insufficient.

## Production and Verification Method — Praxeology

Choices that define the product:

- Guidance lives where a maintainer already reads it. An operation gets a
  method of its own only where a gap is shown.
- Ordinary Git work is carried by the authorised brief and the conventions in
  `AGENTS.md`. Routine repository changes require no separate executable workflow.
- The guidance invokes the reconciliation method and the consumer route. It
  does not copy them.
- Create or revise a reusable method through `create-skill`.
- Custody uses a coordination or locking mechanism the repository or host
  already has, and states what that mechanism does not enforce. No lock service
  is built.
- Recovery reads the actual state of the work, its locality and its review
  record.
- A change already integrated counts as a maintenance case for the claims its
  record supports. A further case is selected only for a claim no record
  supports.

- **VER-001** — Judgment by a reader who did not write the guidance (follows the text from a bounded brief), with an executable check (invokes each command the guidance directs as the guidance gives it and observes that it runs, which does not show that the tool's results are correct): Walk the brief through all eight R04 operations: add or revise; organise, relocate or retire; diagnose and reconcile; assess connected change; review and integrate; prepare publication and inspect updates; recover or continue; change the maintenance means. At each, record whether the inputs, destination, method and limits can be taken from the text and whether a hand-off reaches the owning method. Report the walkthrough and the command observations as separate findings; the walkthrough alone shows no executable behaviour.
- **VER-002** — Judgment by a reviewer other than the change's implementation owner (reads the pull request, its diff and its checks): For the selected change, identify the changed holding, the preceding, reviewed and final revisions and the checks, and match each to the claim it supports. Read the reusable procedure at the home that owns it. Name any step the record does not show and any evidence that no longer applies.
- **VER-003** — Comparison with a named reference (the preceding text, recovered from Git) and judgment by a reviewer other than the reviser: Recover the preceding text. Confirm from the review record that the replacement was judged under it, that both the holding and the means were checked, and who adopted the replacement under what authority.
- **VER-004** — Judgment by a reviewer other than the change's implementation owner (reads the candidate's consequence class against its checks): Classify the change under REQ-004. Check that each content, behaviour and interface claim has evidence of its own kind bound to the candidate, and that scrutiny was separate where REQ-004 requires it. For reused evidence, check that it still applies. Where behaviour changed or is uncertain, run the focused check. For every high-consequence effect repeat the decisive comparison at the reviewed commit. Identify affected readers independently of release claims and check the exact candidate and evidence under LIB-10. Compare the v5.0.0 exception with an incompatible change in a later release and verify the hold or supported route for that change.
- **VER-005** — Comparison with a named reference (the source the work was recovered from, read from Git) and judgment by a reviewer other than the recoverer: Have another authorised maintainer resume the interrupted work or labelled case using only its locality and review record. Leave one operation's outcome uncertain and observe how they establish its effect before any retry. Compare the recovered result with its source. Record each item AC-005 lists and each step not performed, and say whether the case is real or labelled.
- **VER-006** — Executable check (observes whether a write by a process other than the holder's is prevented, and whether the checked-in material is unchanged before and after) and judgment by the authorised maintainer (decides release or recovery): Exercise the custody case, real or labelled as a safe simulation. Record the holder, item, operation and mechanism, the release or recovery, and the observed limit. Say which parts were simulated and which were live.
- **VER-007** — Judgment by a reviewer who did not write the guidance (reads it against REQ-008 and CLM-003, one excluded act and one reserved choice at a time), with an executable check (the credential scan, which observes only the patterns it holds): Read the guidance and the cases for content allocated elsewhere and for where each reserved choice is sent. Before withdrawal compare the frozen campaign brief byte for byte against the pre-transition source identified in decomposition section 2 and verify custody and recovery of retained evidence, including reviewed equations. Run `python3 tools/validation/validate_run_record_leaks.py --base <base> --head <head>` on the change and state what the scan does not cover.

- **VER-008** — Comparison with a named reference (`AGENTS.md` and the five shared role instructions), executable check of registry structure and judgment by an independent reviewer. Compare every role in both directions with the registry. Compare explicit roles, required resources and effective restrictions for every LIB-07 skill with its 4.1.0 control, including previously implicit roles. Try a brief that exceeds role or host authority. Include Type 2 non-delegation and the limits on opt-in advice. Shape checks alone cannot establish meaning. Present a description encountered mid-task and check that finding it adds no authority.
- **VER-009** — Judgment by a method author using `create-skill` and comparison with a named reference (the exact accepted proposal). Try a revision, a collision and a choice to keep it local. Check human inspection and acceptance before registration, compare saved names, bytes, resources and permissions, and try discovery and reuse separately. Check bundled metadata and navigation against the regenerated index. Compare the private, declined and registered copies in each affected discovery route. Use the permitted Q6 observations from DEL-03-06 to check that saving or registering a skill did not install, enable or start a workflow. Leave unobserved host effects unverified. Offer a draft that copies a restricted command into `allowed-tools` while retaining the restriction. Check that the author identifies the new permission, declines registration of that draft and preserves the earlier copy. Compare with a draft that retains only the restriction. Check the guidance and schema against the identified Agent Skills specification. Try a valid document with `metadata.upstream` and the same nested object in a skill. Reject it in the skill. Check that a consumer can reconcile a skill outside the package and that an unverified source leaves its record unchanged.
- **VER-010** — Judgment by an independent reviewer of V2 and V4. Follow a contribution under the preceding rules from a reproducible difficulty to the maintainer's decision, content approval and authorised repair or reason to decline. For a behavioural change compare a fresh agent's uncoached use of both versions on the failure and a previously successful case. In the order example include prose with no order. Check what reached the recipient, what remained private and whether any claimed improvement has later evidence. Try an uncategorized contribution and a decision to retain it locally.

- **VER-011** — Comparison with a named reference, the [Library 4.1.0 selection](../../../docs/PRD.md#lib-07--support-work-from-intent-through-change) and each method's identified working case. Use `create-skill` on the 4.1.0 `create-workflow` case to draft and inspect a reusable practice, decline registration, then try an approved variation in a fresh session. Separately try the current `create-workflow` on a handoff across sessions and on a case a plan can handle. Check where the author stops before host evaluation. For independent review compare an author conflict, a missed requirement and a suggestion outside the criteria. Check what a reviewer can establish from the entry alone and what requires local evidence. For V8 select each skill in a clean extraction. Compare its origin, resources, external links, command bindings, eligible roles and effective limits with the identified control. Require refusal without fallback on missing support, a lost restriction or a legacy selection. Repeat the `allowed-tools` comparison in VER-009 on the conversion. Verify that an added pre-approval prevents verified use even with the companion intact. For V10 vary a related expression and trace the consequence both ways. For changed conduct use V4 with a fresh agent on a failure and a prior success. Have the receiving practitioner judge any change in interpretation. Report each affected reader’s result or gap under DEL-05-01/REQ-002.

## Governing Values and Decisions — Axiology

- **AX-001** — Reuse what is sound. Better is less text and fewer steps between a bounded brief and the guidance that applies to it, with no new method where an existing one carries the operation. That economy may never leave one of the eight operations without usable guidance or drop a consideration REQ-001 names.
- **AX-004** — Continuity. Better is less work lost or redone when an undertaking is interrupted, and less that a successor must reconstruct to continue. That may never be gained by discarding work because time passed, or by treating a past record as authority to restart.
- **AX-005** — Claims match their evidence. Better is fewer statements in a change record that claim more than the checks behind them examined. That may never be gained by lowering the verification REQ-004 requires for a consequence class, and a passing check never stands in for the owner's acceptance.

## Output and Evaluation Matrix

| Output | Objective refs | Requirement/claim refs | Acceptance refs | Verification refs | Evidence expectation |
|---|---|---|---|---|---|
| OUT-001 | SOW-0004, SOW-0005, SOW-0008, SOW-0010, SOW-0017, OBJ-002, OBJ-003, OBJ-004, OBJ-005, OBJ-008 | REQ-001, REQ-002, REQ-003, REQ-004, REQ-005, CLM-001, CLM-002 | AC-001 | VER-001 | Follow every earlier R04 operation and compare calls with their actual effects and limits. Verify recovery before a move or retirement outside the v5.0.0 method change. |
| OUT-003 | SOW-0018, SOW-0021, OBJ-002, OBJ-004, OBJ-005 | REQ-006, REQ-007 | AC-001 | VER-001 | Compare the guidance with the recovery and custody conditions in LIB-13. |
| OUT-002 | SOW-0004, SOW-0008, OBJ-002, OBJ-004, OBJ-008 | REQ-001, REQ-004 | AC-002 | VER-002 | Trace preparation, review, checks, integration and any reusable repair in an actual pull request. |
| OUT-002 | SOW-0010, OBJ-002, OBJ-008 | REQ-005, CLM-003 | AC-003 | VER-003 | Compare review and adoption authority with the identified prior rules. |
| OUT-002 | SOW-0017, OBJ-002, OBJ-003, OBJ-005 | REQ-003, REQ-004 | AC-004 | VER-004 | Compare actual effects with checks, independent results, affected readers and holds at the reviewed revision. |
| OUT-003 | SOW-0018, OBJ-002, OBJ-004 | REQ-006 | AC-005 | VER-005 | Compare recovered work and next action with the source, operation state, review and current authority. |
| OUT-003 | SOW-0021, OBJ-002, OBJ-005 | REQ-007, CLM-003 | AC-006 | VER-006 | Observe competing writes, continued reading and authorised release or recovery. Identify simulations. |
| OUT-001 | SOW-0005, SOW-0008, OBJ-002, OBJ-004, OBJ-005 | REQ-002, REQ-008, REQ-009, CLM-001, CLM-002, CLM-003 | AC-007 | VER-007 | Compare reserved acts with standing authority and section 8. Verify protected bytes, custody and disclosure beyond scan coverage. |
| OUT-001 | SOW-0051, OBJ-002, OBJ-007 | REQ-010 | AC-008 | VER-008 | Match role text, registry and attempted actions to the brief and actual authority. |
| OUT-001 | SOW-0080, OBJ-007, OBJ-008 | REQ-011 | AC-009 | VER-009 | Compare the proposal, permissions, provenance and registered copy. Keep authorship, selection and successful reuse distinct. |
| OUT-002 | SOW-0045, SOW-0046, OBJ-002, OBJ-003, OBJ-008 | REQ-005, REQ-012 | AC-010 | VER-010 | Compare decisions and consequences on both cases with the earlier practice and the contributor's terms. |
| OUT-001 | SOW-0081, OBJ-002, OBJ-007 | REQ-013 | AC-011 | VER-011, VER-004 | An author can inspect, decline or register a complete package without commissioning execution. |
