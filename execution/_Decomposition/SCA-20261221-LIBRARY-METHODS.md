---
name: library-methods-amendment
description: Decide the scope and impact of carrying Library methods into Agent Skills and optional executable workflows.
metadata:
  kind: proposal
  surface: reference
---
# Carrying Library methods into use

**SCA-20261221-LIBRARY-METHODS · Group 1 proposal**

Can a practitioner take up a useful method, change how an agent uses it
and still tell what another person can rely on? Consider a team following
an accepted amendment. An agent can find every new skill while a caller
still reads the old instructions. A workflow can finish while nobody has
examined that caller. The team needs to be able to discover both facts,
including when it chooses to work without the workflow.

**Decision requested.** Accept or correct the change and impact below
as the basis for preparing the exact amendment. Keep the eight packages,
nine objectives and 21 existing deliverable identities. Give three results
an accountable home of their own. Keep the people who maintain the methods
responsible for what they mean.

| Proposed addition | What the owner would answer for | When the work is done |
| --- | --- | --- |
| PKG-03 · `DEL-03-06_amendment-workflow` | The software maintainer supplies one optional T3 Code definition for following an accepted amendment into use. | V9 exercises the definition, including an interruption and an unresolved return. Maintenance follows the supported definition. Further workflows require a Q7 decision. |
| PKG-05 · `DEL-05-04_skill-transition` | Library Agent 0 integrates the 21 conversions and examines the selection as a whole. | Each earlier use is accounted for, the assembled offering is exercised and the remaining losses or holds have an owner and disposition. Incompatible changes stay held. Ongoing publication stays with DEL-05-01. |
| PKG-06 · `DEL-06-04_practice-trials` | A method maintainer develops the six LIB-18 candidates with practitioners. | Each has a reasoned disposition. Give any retained work an agreed maintainer. A revision, an example, a local practice or no addition can be the right outcome. |

The last two contributions are finite. A trial creates no obligation to
publish. If a useful result has no willing maintainer, return that choice
to the owner before adding it. For a change intended to affect conduct,
give a fresh agent a representative case without the author's conclusions.
Test benefit separately in subsequent work. Keeping the definition
separate from the method lets a project decline the runtime and still
conduct the same examination.

## What governs the proposal

The owner accepted the whole [Library PRD at the merge of #97][prd]
and directed preparation of the impact in the [acceptance decision][decision].
The reviewed file at `f210bc2` and the merged file at
`e1383cab8a19a9ee3c243aa925ac6d2a80a4f410` are identical. This revision
is the source for the comparisons here. Section 7 keeps the earlier
allocation in force until amended.

| Source | Standing and use |
| --- | --- |
| [Accepted allocation](_LATEST_ACCEPTED.md) and [Group 3 decision][group3] at `6c0c90f` | Retain SCA-20261214-LIBRARY-SUCCESSOR, the corrected Group 2 identity decision, audit, earlier bases and frozen evidence. The two working registers still match the accepted payload. The working text pins five formerly relative references to their historical sources. |
| [Working division](PROJECT_DECOMP.md), [scope ledger](ScopeLedger.csv), [deliverable register](Deliverables.csv) and [maintained software structure](../PRODUCT_STRUCTURE.md) | These govern present work with each locality's scope and declared needs. Use the maintained structure for live software. The decomposition also describes the earlier withdrawals. |
| [4.1.0 index][index] and its package sources | The reference offering for the 21 methods. Earlier editions and project variations keep their own identities, terminology and recovery routes. |
| [Amendment method](../../workflows/scope-change/resources/current-project.md), [project division](../../workflows/project-decomp/resources/contract.md#mixed-undertakings) and [software examination](../../workflows/software-decomp/resources/contract.md#group-1-sources) | Use the methods at the merged revision. Keep one project division and examine its software separately. Bind each decision to the reviewed commit in the amendment pull request. |

Group 1 changes only this proposal. The PRD, working allocation, acceptance
pointers, scopes, declarations, software and publications stay as they are.

## Scope and objectives

Use **method** for the reusable practice, **skill** for a discoverable
instruction package and **workflow** for executable coordination. A
**definition** can be inspected without running it. A **run** may carry
results obtained earlier. Evidence of selection, delivery, enforcement
and benefit answers four different questions. Read a 4.1.0 `Workflow:`
selection as a request for instructions.

The tables give the proposed changes to the [ledger](ScopeLedger.csv).
Each number under **Objectives** refers to [the existing OBJ identifiers](PROJECT_DECOMP.md#4-objectives-and-their-examinations).
Keep their purposes. Extend their examinations as shown. The changes
supplement the existing protections. Each existing item keeps its status
and package. The proposed homes for additions identify who would be
affected. Group 2 would settle the exact mappings.

### Modify existing items

| Scope item | Change to carry forward | PRD and examination | Objectives |
| --- | --- | --- | --- |
| SOW-0003 | Enable discovery by a question brought to the work or a situation encountered in it. Allow more than one description and an uncategorized contribution. | LIB-01, LIB-14, V1, V10 | 001, 007 |
| SOW-0007 | Follow a changed practice into its skills, definitions, tools and examples, and a changed expression back to the practice. Expose an unchanged caller using the earlier rule. | LIB-13, LIB-14, V10 | 003, 009 |
| SOW-0044 | Compare a private variation with its source and proposed replacement. Keep a deliberate difference. Preserve the right to decline registration or adoption. | LIB-04, LIB-09, LIB-15, V6, V8 | 005, 008 |
| SOW-0051 | Identify the 21 readable workflow packages as the earlier offering. Preserve the selection, roles and resources at that basis. Carry their new expressions under SOW-0081. | LIB-07, LIB-08, V5, V8 | 002, 007 |
| SOW-0065 | Preserve qualified selections and effective restrictions across forms. Distinguish a legitimately absent companion from a lost one. Test competing origins and refuse silent substitution. | LIB-09, LIB-15, V1, V8 | 001, 005, 007 |
| SOW-0068 | Keep all five earlier skills retired. Preserve local selection with zero bundled skills and repeat it with the new skills present. | LIB-08, LIB-15, V5, V8 | 005, 007 |
| SOW-0071 | Keep independent examination possible from the method and project sources alone. Trace an accepted action beyond the diff and withhold closure where evidence is missing. | LIB-17, V4, V9 | 002, 003 |
| SOW-0079 | Bring V1–V10, their interactions, gaps and actual validation in another undertaking to the owner. Distinguish a tie, a harmful change and a comparison that never ran. | LIB-05, LIB-13, §6, Q8 | 006, 008 |
| SOW-0080 | Carry conversational authoring into skill development. Let a person inspect a private draft, choose its destination and decide separately whether coordination merits software. | LIB-07, LIB-14 to LIB-16, V8, V10 | 007, 008 |

### Add new items

| Scope item | Status and proposed home | Result and limit | PRD and examination | Objectives |
| --- | --- | --- | --- | --- |
| SOW-0081 | IN · PKG-02 | Each method owner supplies a complete, independently selectable Agent Skill from one maintained source. Compare each with an earlier working case and account for support files, decisions and limits. | LIB-07, LIB-14, LIB-15, V8 | 002, 007 |
| SOW-0082 | IN · PKG-03 | Supply a repeatable comparison of identified sources, variations, resources and effective restrictions. Expose missing correspondences and distinguish zero comparisons from agreement. | LIB-03, LIB-15, V8 | 003, 005, 007 |
| SOW-0083 | IN · PKG-03 | Supply the first opt-in workflow. Inspection runs no code. The workflow reads the project without changing it, runs only on the chosen host and accounts for past effects on resumption. | LIB-11, LIB-16, LIB-17, V9, Q6 | 002, 004, 005 |
| SOW-0084 | IN · PKG-06 | Have an independent participant compare the two routes on the same actual accepted amendment. Check consequences, omissions, effort and what remains for the next person. | LIB-12, LIB-17, V9 | 003, 004, 006 |
| SOW-0085 | IN · PKG-06 | Examine all six candidates against practice and existing holdings. Test unfamiliar use and give the grounds for keeping, changing or declining each contribution. | LIB-04, LIB-18, V4, V10, Q7 | 006, 007, 008 |
| SOW-0086 | IN · PKG-05 | Examine the assembled transition in an extracted edition, including earlier callers, independent use, refusal, recovery and the optional workflow remaining inactive on receipt. | LIB-09 to LIB-11, LIB-15, LIB-16, V5, V6, V8, V9 | 002, 005, 007 |
| SOW-0087 | OUT · PKG-07 | Building and accepting the vendor-data application belongs to a separate undertaking. The package records the Library boundary only. | LIB-06, §6 validation, Q9 | 007, 009 |

This yields **87 scope items and 24 deliverables** if accepted, with
76 items in scope, ten outside and one undecided. SOW-0033 still concerns
an additional interface beyond the required discovery routes (Q3).
No existing ID is removed, reassigned
or moved. Keep DEL-05-02, MOD-15 through MOD-21 and IF-23 through IF-29
reserved. DEL-03-05 and DEL-05-03 retain their earlier, finite duties
and evidence. Do not give them a new transition.

## Who would have to change what

### The methods stay with their authors

The [present division](PROJECT_DECOMP.md#where-to-take-a-change) and the
package paths in the declarations identify ten owners for 21 methods.
For SOW-0081, each answers for the occasion, contribution, limits,
experience and related expressions in [LIB-14][method]. Test the package
against its predecessor under the preceding rules. Check what the agent
can do with it and what the practitioner can question. A converted file
that passes a format check can still fail this comparison.

| Current contribution | Method count | Use and criteria exposed by the change |
| --- | ---: | --- |
| [DEL-02-01][maintenance] | 1 | Adapt `create-workflow`, its template, entry rules and role guidance together. AC-008 to AC-010 keep role authority, author review before registration and the return of a discovery. |
| [DEL-04-01][bounded], [DEL-04-02][reflect], [DEL-04-03][whole] | 3 | Keep bounded repair, reflection and whole-undertaking reconciliation distinct. Extend the locality comparison and needs in DEL-04-01 AC-007, preserve the formation bases under DEL-04-02 AC-001 and examine the assembled selection in both directions under DEL-04-03 AC-002 to AC-006. |
| [DEL-05-01][publication] | 1 | Keep `compare-library-derivations` usable from its instructions under REQ-009 and AC-009. The comparison tool assists that inquiry. No automatic edits or mandatory session check. |
| [DEL-06-01][definition] | 6 | Preserve the brief, memorandum, two PRD routes, dependency authoring and work ordering. Keep the inputs, human decisions and coverage limits in AC-001 to AC-005. |
| [DEL-06-02][division] | 2 | Preserve both decomposition entries, their shared method and their separate examinations under AC-001 to AC-004. Check both distributed copies when their common source changes. |
| [DEL-06-03][locality] | 4 | Preserve setup, scope authoring, amendment and closure. Extend AC-005 and AC-006 with the independent comparison in SOW-0084. The author and the person applying the change are both ineligible to examine closure. |
| [DEL-07-01][specification] and [DEL-07-02][build] | 4 | Check domain intake, binding, specification and build together. Preserve relative resources, projected schemas, locks, independent expected results and the builder's isolation under V3 and IF-17 to IF-19. |

Reconcile `ScopeOfWork.md`, actual consumer conditions in
`deliverable.yaml`, package locations and check pointers where affected.
For example, [DEL-04-01's declaration][bounded-needs] names both the
dependency instructions and setup entry. A folder move can invalidate
both even if the method still reads well. Preserve the protections of
the earlier seven-locality case and the original reduction in their
own contexts.

### Software and supporting work

The [maintained structure][structure] has 14 live modules and 22 live
interfaces. Retain the existing stewards. The following are structure
signals for Group 2. No new runtime, cross-project registry or required
check follows from them.

| Affected work | Proposed responsibility and decisive check |
| --- | --- |
| [DEL-01-01][entry] with DEL-02-01 and [DEL-03-03][selection] | Keep navigation, role meanings and the selection software under their current owners. Update the public and agent entries, guide and catalog from the tested representation. Try purpose and occasion searches and a conflicting local name (entry AC-001 to AC-003, AC-008 and AC-009). |
| DEL-03-03 · MOD-06 and MOD-07, IF-09 to IF-13 | Reconcile AC-001 to AC-005 with expected companions, populated and empty selections, historical names, command bindings and cross-origin collisions. Keep AC-006 and AC-007 on prerequisites and readers. A legacy selection can never launch a T3 workflow. Restrictions cannot become tool pre-approvals. |
| DEL-03-03 · proposed MOD-22 and IF-30 | Own the comparison operation and its inputs, coverage and results. Reuse MOD-06 descriptions and MOD-07 resolution for each available basis. DEL-05-01 specifies the meaning needed by the adopting practitioner. Avoid a second interpretation of eligibility. |
| DEL-03-06 · proposed MOD-23 and IF-31 | Own the definition and its boundary with the selected T3 Code host. Bind the source, versions, allowed inputs and effects, waits and return to the identified run. Draw the inquiry from DEL-06-03. Keep new examination requests within the project's assignment and access rules. |
| [DEL-03-04][checks] and [DEL-03-01][localities] | Follow moved paths through verification, disclosure, test selection, the tool registry and command examples. Test known, moved and unknown paths under IF-14 to IF-16 and IF-22. Check locality identity, register coverage and setup order under IF-01 to IF-07. The owner retains changes to required checks. |
| DEL-05-04 with DEL-05-01 | Integrate SOW-0086 once. DEL-05-01 adds a check that receipt activates nothing, alongside archive integrity, notices, recovery, migration guidance and actual consumer comparisons (REQ-002, AC-001 to AC-006, IF-20 and IF-21). Check an extracted edition outside discovery and watched directories. |
| [DEL-02-03][account] and [DEL-08-01][teaching] | Reconcile current Program and teaching passages with edition-specific vocabulary. Preserve authorship, dated examples and [the earlier App exchange][exchange]. Leave DEL-02-02's earlier reference case and DEL-03-02's evaluator recovery intact. IF-08 continues to protect the preserved lenses. |
| DEL-06-04 with [DEL-08-02][evidence] | Start from the six [LIB-18 cases][candidates]. App decides whether to contribute its own work. A maintainer and practitioner assess the case and destination. DEL-08-02 examines transfer and cost separately. Revise its AC-005, VER-005 and [seven-case input][evidence-needs] to account for V8–V10 as well. |

**What could fail in use?** The current declarations contain 270 needs,
including 25 external references and two unresolved sources, one for
exclusive custody and one for a reader combining origins. Following
the declared consumers of DEL-03-03 reaches the other 20 deliverables.
That reach is a reason to inspect a use. It gives no reason by itself
to rewrite a scope or impose a single execution order. Four observations
change how the work should proceed.

1. **A package can look complete.** Fourteen of 21 packages carry
   `execution.json`. In a disposable copy of 4.1.0, removing it from
   `project-setup` broadened direct resolution from WORKING_ITEMS to four
   roles, the same as the intact `bounded-reconciliation` package. Restoring
   it restored the single role. [That default][default] is legitimate for
   the latter. Eleven packages link outside their directories. Follow
   those references to distinguish optional reading from a prerequisite.
   Test a missing shared tool and an unbound target separately.
2. **An index can pass one reader and fail another.** The [generator][generator]
   can include both kinds, but [the current test][empty] expects no
   bundled skills. [App's desktop comparison][reader] expects each name
   to match a directory containing `WORKFLOW.md`. Keep its [4.1.0 pin][desktop]
   separate from [App's development selection][app-dev] and
   [SWBPIPE's][pipe-dev], which cite 3.11.0 at those revisions. Preserve
   these choices. A pin refusal proves no further incompatibility.
3. **A local change can lose its source.** The [Library schema][metadata]
   stores the upstream path and edition together in an object.
   [Agent Skills][skills] expects string values in metadata. Before
   deciding the representation, try a deliberate variation against a
   predecessor, a replacement and a missing baseline. Preserve provenance
   without advancing adoption on a partial comparison.
4. **Saving can have effects.** The [reference T3 loader][loader] can
   evaluate code on save. Keep receipt and inspection outside loaders.
   In an authorized trial, interrupt a run, change an input at the same
   path and distinguish a fresh reading from [replayed evidence][replay].
   Inspect retained data, cancellation, outstanding requests, uncertain
   effects and server loss before resuming. Never retry an uncertain
   effect blindly or move to a different server without authority.
   The host controls evaluation, delivery, enforcement and retention.

## What can proceed and what must wait

1. **Amendment.** Group 2 would name the exact edits to the division,
   both registers, maintained structure and affected contracts, with
   permitted writes and propagation owners. Keep historical decisions
   at their revisions. Group 3 requires independent examination of the
   resulting candidate. After acceptance use incremental setup for the
   three new localities and authorized revisions. Extend DEL-04-01's
   declared needs to cover the additions. Follow accepted work into
   actual uses under independent closure.
2. **Selection.** Try the representation in a copy through DEL-03-03
   before DEL-01-01 changes production navigation. For every affected
   named interface, including a representation trial, DEL-05-01 must
   exercise the maintained reader or fixtures against the exact candidate.
   Hold an incompatible or unresolved change for a supported path or
   coordinated adapter. I5 still needs a combining reader or independent
   fixture. A single-root check cannot settle that issue. Rebuild the
   index from the assembled sources. Regenerate design schemas and
   reading editions only where their owning sources change.
3. **One usable path.** Compare the 4.1.0 amendment instructions with
   their new skills on the same accepted change. Try a variation in a
   fresh session, decline it, and recover the original. Exercise the
   inquiry without Workflows. Then, where authorized, follow the same
   change across a wait with the definition. Use this transition once
   its amendment is accepted and the host permits the trial. Keep the
   earlier method available to judge the transition itself. An independent
   examiner should expose a consequence outside the edited files and
   distinguish an outstanding obligation from a closed one. Compare every
   converted method on its own prior use.
4. **Limits.** Q2 and Q5 leave the supported transition and compatibility
   period open. Q6 requires actual host authority and tested configurations.
   Q7 and Q8 leave further offerings and publication with the owner.
   Preserve the [existing unresolved conditions](PROJECT_DECOMP.md#7-open-issues)
   wherever they still bear on a use. Keep independent work moving.

The practitioner will describe the first vendor case from their own
practice and materials before development. The Program owner determines
its home. A permitted T3 Code simulation can illuminate an interaction.
Actual use in App and fitness in engineering practice need separate
evidence. The Library can examine transfer in another authorized
undertaking without waiting for that case.

[prd]: https://github.com/sgttomas/chirality-library/blob/e1383cab8a19a9ee3c243aa925ac6d2a80a4f410/docs/PRD.md
[decision]: https://github.com/sgttomas/chirality-library/pull/97
[group3]: successor/checkpoint_snapshots/GROUP3-20261214T142609Z/DECISION.md
[index]: https://github.com/sgttomas/chirality-library/blob/3d7f6794cc0c180bff71706fe55ca86e71c3edaa/workflows/index.json
[method]: https://github.com/sgttomas/chirality-library/blob/e1383cab8a19a9ee3c243aa925ac6d2a80a4f410/docs/PRD.md#lib-14--find-and-develop-a-method
[candidates]: https://github.com/sgttomas/chirality-library/blob/e1383cab8a19a9ee3c243aa925ac6d2a80a4f410/docs/PRD.md#lib-18--develop-skills-from-practice
[structure]: ../PRODUCT_STRUCTURE.md#interface-register
[exchange]: https://github.com/sgttomas/chirality-library/blob/e1383cab8a19a9ee3c243aa925ac6d2a80a4f410/docs/SYSTEM_ARCHITECTURE.md#a-workflow-from-library-to-app-to-engine
[default]: https://github.com/sgttomas/chirality-library/blob/3d7f6794cc0c180bff71706fe55ca86e71c3edaa/workflows/README.md#L63-L70
[generator]: https://github.com/sgttomas/chirality-library/blob/e1383cab8a19a9ee3c243aa925ac6d2a80a4f410/tools/validation/build_workflow_index.py#L296-L330
[empty]: https://github.com/sgttomas/chirality-library/blob/e1383cab8a19a9ee3c243aa925ac6d2a80a4f410/tools/validation/test_workflow_catalog.py#L95-L112
[reader]: https://github.com/sgttomas/chirality-app/blob/833bc3afa862978c32da48ee058dfb772d55de7f/apps/desktop/scripts/workflow-receipt.mjs#L150-L166
[desktop]: https://github.com/sgttomas/chirality-app/blob/833bc3afa862978c32da48ee058dfb772d55de7f/apps/desktop/library.json
[app-dev]: https://github.com/sgttomas/chirality-app/blob/833bc3afa862978c32da48ee058dfb772d55de7f/AGENTS.md#L137-L148
[pipe-dev]: https://github.com/sgttomas/SWBPIPE/blob/4fb3e159f756778893c6c910f2dde0029772c6da/AGENTS.md#L114-L125
[metadata]: https://github.com/sgttomas/chirality-library/blob/e1383cab8a19a9ee3c243aa925ac6d2a80a4f410/docs/document-metadata.schema.json#L75-L99
[skills]: https://github.com/agentskills/agentskills/blob/217be548739f21d6008915c29aefe320ea1a90af/docs/specification.mdx
[loader]: https://github.com/pingdotgg/t3code/blob/7d83e0cad934e53da313b1e4e410695d9706669d/apps/server/src/workflows/WorkflowRuntime.ts#L806-L826
[replay]: https://github.com/pingdotgg/t3code/blob/7d83e0cad934e53da313b1e4e410695d9706669d/skills/t3-workflows/SKILL.md#L361-L369
[entry]: ../PKG-01/DEL-01-01/ScopeOfWork.md#completion-and-reliance-basis--epistemology
[maintenance]: ../PKG-02/DEL-02-01/ScopeOfWork.md#completion-and-reliance-basis--epistemology
[account]: ../PKG-02/DEL-02-03/ScopeOfWork.md#completion-and-reliance-basis--epistemology
[localities]: ../PKG-03/DEL-03-01/ScopeOfWork.md#completion-and-reliance-basis--epistemology
[selection]: ../PKG-03/DEL-03-03/ScopeOfWork.md#completion-and-reliance-basis--epistemology
[checks]: ../PKG-03/DEL-03-04/ScopeOfWork.md#completion-and-reliance-basis--epistemology
[bounded]: ../PKG-04/DEL-04-01/ScopeOfWork.md#completion-and-reliance-basis--epistemology
[bounded-needs]: ../PKG-04/DEL-04-01/deliverable.yaml
[reflect]: ../PKG-04/DEL-04-02/ScopeOfWork.md#completion-and-reliance-basis--epistemology
[whole]: ../PKG-04/DEL-04-03/ScopeOfWork.md#completion-and-reliance-basis--epistemology
[publication]: ../PKG-05/DEL-05-01/ScopeOfWork.md#completion-and-reliance-basis--epistemology
[definition]: ../PKG-06/DEL-06-01/ScopeOfWork.md#completion-and-reliance-basis--epistemology
[division]: ../PKG-06/DEL-06-02/ScopeOfWork.md#completion-and-reliance-basis--epistemology
[locality]: ../PKG-06/DEL-06-03/ScopeOfWork.md#completion-and-reliance-basis--epistemology
[specification]: ../PKG-07/DEL-07-01/ScopeOfWork.md#completion-and-reliance-basis--epistemology
[build]: ../PKG-07/DEL-07-02/ScopeOfWork.md#completion-and-reliance-basis--epistemology
[teaching]: ../PKG-08/DEL-08-01/ScopeOfWork.md#completion-and-reliance-basis--epistemology
[evidence]: ../PKG-08/DEL-08-02/ScopeOfWork.md#completion-and-reliance-basis--epistemology
[evidence-needs]: ../PKG-08/DEL-08-02/deliverable.yaml
