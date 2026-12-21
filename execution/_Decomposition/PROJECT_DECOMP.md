---
name: library-successor-decomposition
description: Allocate the Library's scope and identify how to examine the contributions together.
metadata:
  kind: instruction
  surface: requirements
---
# Chirality Library — Successor decomposition

**What can someone rely on?** Who answers for what a reader
can learn from the Library, what its software actually does and what
another person can tell from the result? Start with [the division of
work](#8-deliverables-and-formation-obligations), [one way to try it](#examination-and-integrated-path)
and [the amendment](#9-what-changes-and-when).

The owner accepted [Group 1](successor/_LATEST_GROUP1.md) at `4f25d54`
and Group 2 at `cd3d682`, with the [transition identifier correction](successor/_LATEST_GROUP2.md). The
[acceptance pointer](_LATEST_ACCEPTED.md) identifies the governing
revision, independent examination and preceding allocation. This text
takes effect only on final acceptance. Until each scope is amended,
its earlier commitments, checks and meaning under the
[predecessor](https://github.com/sgttomas/chirality-library/blob/2fb826235e1d7c859f2498bc3f6e21c31214a7b0/execution/_Decomposition/PROJECT_DECOMP.md) continue to govern that work.

## 1. One question through several forms

A map reports no exceedances at two wells. At one, every scheduled
sample was tested. At the other, the laboratory has sent no results.
A person wants to decide which wells to sample next year.

| Where the question arises | What someone should be able to do | What could still go wrong |
| --- | --- | --- |
| A displayed result | Follow either well to the observations, coverage, rule and limits behind the result. | The application reports a correct count and leaves the two situations indistinguishable. |
| A conversation about the plan | Ask which decision the evidence supports. Try a design that exposes missing observations. | A test repeats the computation without challenging the decision it informs. |
| Someone else's work | Teach the distinction. Try the check on a case in which a different comparison goes unread. | The lesson works only for someone who knows the original example. |
| A return to the Library | Show the failure to a maintainer. Try a revision on both a missed case and a case the earlier method handled well. | Fixing one example narrows what the next user can notice. |

The [two wells](../../docs/PRD.md#lib-07--support-work-from-intent-through-change)
are illustrative. The [order checker](../../docs/PRD.md#1-what-did-the-check-examine)
offers a different instance of the distinction. In both, a caller can
lose information between the thing examined and the person deciding.
The Library can provide a method, a reliable operation and a test of that
loss. The practitioner decides what the evidence warrants in the field.

This is a way to test the division of work. If every part
could succeed while the recipient still cannot tell the two cases apart,
we have missed a responsibility or a connection between contributions.

## 2. Basis of the change

| Source | What it settles |
| --- | --- |
| [Accepted product requirements](https://github.com/sgttomas/chirality-library/blob/2fb826235e1d7c859f2498bc3f6e21c31214a7b0/docs/PRD.md) at [the merge of PR 86](https://github.com/sgttomas/chirality-library/commit/2fb826235e1d7c859f2498bc3f6e21c31214a7b0) | The owner accepted the whole document at reviewed head `42e6848e5ffb2f2138791ed166c6c5213351feca` and directed decomposition. [The decision](https://github.com/sgttomas/chirality-library/pull/86) covers LIB-01 through LIB-13, the transition and section 6 with Q1–Q4 open. No annex or exclusion from that document. |
| [Program architecture](../../docs/SYSTEM_ARCHITECTURE.md#the-surfaces-of-the-program), [Framework](../../docs/thesis/CHIRALITY_FRAMEWORK.md#whose-capability-is-extended) and the examples | Grounds for interpretation. A description of a possible exchange cannot commit another project to supply it. |
| [Predecessor](https://github.com/sgttomas/chirality-library/blob/031716443c329e8a412071674da62bbc48703a5e/docs/PRD.md), [earlier allocation](https://github.com/sgttomas/chirality-library/blob/2fb826235e1d7c859f2498bc3f6e21c31214a7b0/execution/_Decomposition/PROJECT_DECOMP.md#4-scope-ledger-reconciled-to-the-owner-direction), existing scopes and declarations | Source of inherited identities, obligations and departures. Earlier O, R and A references keep their earlier meanings. Older uses of Root can mean the Library. The historical evidence remains at its own revision. |
| [Project method](../../workflows/project-decomp/resources/method.md#preparation-and-checkpoint-groups) and [contract](../../workflows/project-decomp/resources/contract.md) | `chirality-root:bundled:workflow:project-decomp` governs this mixed undertaking. The work uses the existing method while its successor is still to be developed. |
| [Software examination](../../workflows/software-decomp/resources/method.md#group-1-preparation--basis-normalized-scope-vocabulary-objectives) and [current scope change](../../workflows/scope-change/resources/current-project.md#group-1--change-and-impact) | The former informs the software observations below. The latter governs the effects on accepted work. Review change and impact with this first decision, then examine exact changes and their consequences with the structural proposal. |

The reference revision for existing material is
`2fb826235e1d7c859f2498bc3f6e21c31214a7b0`. The accepted PRD has SHA-256
`f38caefc2ae039904228f739b6e5fc9e7f0939434893402ae6c56a8ab004bf50`.
The [reviewed catalog](https://github.com/sgttomas/chirality-library/blob/031716443c329e8a412071674da62bbc48703a5e/workflows/index.json)
named by LIB-07 supplies the starting identities. A published edition and
the revision a particular project uses can differ from both.

**Shared constraints.** Preserve authorship, privacy, the authority to
decide, historical recovery, independent use and adoption, and the
protections on consumer interfaces. The [standing instructions](../../AGENTS.md)
continue to govern the Library. Neither a proposed method nor a decision
in another project changes them. Existing scopes and checks govern their
respective work until their amendments take effect.

## 3. Vocabulary map

| CanonicalTerm | Synonyms | Notes |
| --- | --- | --- |
| Undertaking | Job, inquiry | Purposeful work that can change as someone learns. A question can lead to a different undertaking. |
| Holding | Library material | What the Library offers for use or reference, with a source, standing and limits. One file may contribute to several uses. |
| Expression of understanding | Account, explanation, example | Something another participant can examine, vary or use. A person can contest it while preserving the author's original. An instruction directs action. A tool performs an operation. |
| Distinction | Difference consequential for a use | Two apparently identical results may justify different acts. The use and grounds matter. |
| Recipient | Reader, practitioner, consuming agent or application | The immediate caller and the person relying on the result can be different. Identify which of them an examination reaches. |
| Need | Condition for using an input | What the recipient requires. An offer, a commitment, delivery, receipt and use are separate matters. |
| Role | Capacity in an assignment | Identifies a contribution. Permission and accountability come from the people and systems able to grant or assume them. |
| Method | Reusable way of working | A workflow names and packages a method. A skill is a separately selectable instruction. A particular assignment supplies its own terms. |
| Active, preserved, retired | Offered for current use, held for inquiry, withdrawn from the offering | Preserved lenses remain findable with limits. Retired identities have historical sources. An earlier edition retains its own contents. |
| Package, deliverable, artifact | Accountable home, bounded contribution, instance of an output | One package answers for each scope item. A deliverable can support several uses. Producing another instance need not create another deliverable. |
| Module, interface | Part of software, contract across a boundary | Software structure and the division of work answer different questions. A public contract can outlive a particular implementation. |
| Verification | Examination against a stated requirement | Identify the exact subject, expectation and evidence. A comparison that did not run provides no passing result. |
| Validation in use | Examination of fitness and cost in another undertaking | Ask what changed for whom and on what evidence. Lack of participation leaves an evidence gap. A fair trial can find no advantage. |
| Edition, adoption | Published source, consumer's choice | An integrated change, a published edition, an inspected difference and an adopted revision are different states. |

## 4. Objectives and their examinations

The first four rows ask what the Library is for. The other five retain
the meanings of the [existing objectives](https://github.com/sgttomas/chirality-library/blob/2fb826235e1d7c859f2498bc3f6e21c31214a7b0/execution/_Decomposition/PROJECT_DECOMP.md#3-accepted-objectives).
All nine apply together. A benefit to a recipient cannot waive a
protection on the way the work is done.

| ObjectiveID | Statement | What would discriminate success from an apparent success |
| --- | --- | --- |
| OBJ-006 | A person and agent elsewhere can pursue a consequential question they encountered through the Library, including whether the intended work is worth doing. | Bring an unfamiliar job. Identify an alternative, a justified refusal or a reason to continue. Compare with equally capable agents and ordinary resources. Look for another explanation and for effort shifted to others. |
| OBJ-007 | A recipient can use a contribution without its author and recognize where reliance must stop. | V1 to V3. Trace a displayed result back to its basis. Change the use while keeping the data fixed. See whether the recipient can detect the loss of adequacy. |
| OBJ-008 | Another participant can learn a distinction, challenge it and return a case that changes how the practice itself can be examined. | V2, V3 and V4. Keep the earlier version. Try a change outside its original circumstances, including a case where declining the change is justified. |
| OBJ-009 | A reader can examine and challenge the Program's account of its identity and relationships without speaking for another participant. | V7. Separate the author's proposition, another project's commitment, observed behaviour and a possible future use. Identify who can change each. |
| OBJ-001 | A maintainer can locate the applicable holdings, instructions, basis, work and unresolved conditions for a bounded undertaking. | V1. Begin at the entry, then try a missing resource or a collision of names. |
| OBJ-002 | A maintainer can prepare, verify, integrate and recover a change using the Library, including a change to the means of maintenance. | V4 and V5. Examine both the result and the method used, including interruption. |
| OBJ-003 | A scoped change leaves affected accounts, grounds, actions and values coherent for their uses or exposes the unresolved conflict for decision. | V2, V4 and V7. Follow a change of meaning into a second form or a dependent use. |
| OBJ-004 | Participants can coordinate action from local goals and actual input conditions, revising the route as evidence changes. | V4. Meet a preliminary use and leave a later one held. Continue independent work without requiring a complete graph. |
| OBJ-005 | Consumers can obtain identified material, inspect changes and choose adoption while the Library preserves history and prepares dependable editions. | V1, V5 and V6. Leave one copy on its prior basis and exercise an affected reader with an incompatible change. |

The Library can answer for what it makes possible and for the quality of
the examination. It cannot promise a discovery. The owner needs to see
what happened in another undertaking, including a lack of advantage,
before judging the benefit. An unavailable comparison stays unverified.

## 5. Structured scope of work

[ScopeLedger.csv](ScopeLedger.csv) is the sole item-level scope table for
this allocation. Read `SourceRef` against the accepted PRD. `LIB` entries
identify requirements, `V` entries identify the seven examination cases
and `Q` entries identify open decisions. Section 6 references distinguish
the product acceptance judgment from validation in someone else's work.
`ObjectiveIDs` identifies the outcome an item supports or protects.
The scope statements and qualifications belong together.

| Where to look in the ledger | Question to ask of the scope |
| --- | --- |
| SOW-0036 through SOW-0050 | Where can a reader challenge a claim, a caller expose a limitation, a learner try an alternative and a maintainer receive a correction? How will we examine what happened? |
| SOW-0051 through SOW-0065 and SOW-0080 | What must remain usable across the selected methods, including data applications, workflow creation, decomposition and reconciliation? |
| SOW-0066 through SOW-0078 | Which changes have to land together, what remains protected and where is a decision or outside contribution needed? |
| SOW-0079 | Can the owner judge the combined result with its actual limits? |
| SOW-0001 through SOW-0035 | Which earlier duties and boundaries still matter? Which production obligations have ended? |

### Readings accepted at Group 1

- **D1 · Keep identities meaningful.** SOW-0001 through SOW-0026 carry
  the continuing subjects of the earlier ledger. The historical formation
  work need not be repeated. SOW-0027 through SOW-0031 retain exclusions.
  SOW-0032 excludes any additional archival removal beyond the accepted
  transition. SOW-0033 leaves an optional interface undecided. SOW-0034 and
  SOW-0035 are outside delivery under the earlier R18 amendment. Their
  historical recovery is still required. No ID is reassigned.
- **D2 · Use one project basis.** Start from what people can do with a
  contribution. Apply the software examinations where executable parts
  matter. Try the order question on the other work too. What must exist
  before someone can examine the result? Use what we learn to develop
  the shared method. Do not require a book or a course to have software
  modules.
- **D3 · Examine transfer.** Make the comparison and the opportunity
  to return a challenge part of the work. People outside the Library
  choose whether to participate. No assumed uptake or benefit can
  substitute for their experience.
- **D4 · Distinguish transition from continuing use.** The reductions,
  repairs to retained callers and method modernizations have an end.
  Continued discovery, use, maintenance, learning and recovery remain.
  The selection in LIB-07 sets the transition boundary. It creates no
  permanent count of methods.

## 6. What changes for the existing work

These are the Group 1 impacts on the current contracts.
Section 9 specifies the resulting amendments. The source links identify the live scopes at the
reference revision. The eight declarations contain 61 needs. Of the six
reported as unknown, three lack an identified supplier within the Library,
two refer to external history and one concerns an obsolete reporting
proposal. I1, I2 and I4 below distinguish their consequences.

| Existing scope | What to carry forward or reconcile before changing it |
| --- | --- |
| [DEL-01-01 · Discovery](../PKG-01/DEL-01-01/ScopeOfWork.md) | AC-001 to AC-005. Entry, named sources, working links and missing-resource behaviour must survive a smaller offering. Check what a recipient can find when a lens is preserved or a name retired. |
| [DEL-02-01 · Maintenance](../PKG-02/DEL-02-01/ScopeOfWork.md) | Use the prior method for its replacement. Keep the frozen PDF campaign brief in CLM-003 byte-identical through removal of the surrounding machinery. Keep review and custody protections. |
| [DEL-02-02 · Shared meaning](../PKG-02/DEL-02-02/ScopeOfWork.md) | AC-001 to AC-004. Retain the earlier sources' original standing. Examine new identity claims against public evidence. The three historical references in OUT-001 are held elsewhere. No new private prerequisite follows. |
| [DEL-03-01 · Tools](../PKG-03/DEL-03-01/ScopeOfWork.md) | OUT-003 still names the preparation skill. REQ-001 and AC-001 still require legacy creation. Move guidance, replace that criterion with refusal without writes and retain AC-002's live readers. Keep affected-interface protection. Reconcile the obsolete external report condition. |
| [DEL-03-02 · Former evaluator](../PKG-03/DEL-03-02/ScopeOfWork.md) | Preserve AC-007 and AC-008 on historical recovery and present absence. CLM-006 separately says the later evaluation methods stay. That is the clause affected by the new retirement. |
| [DEL-04-01 · Reconciliation](../PKG-04/DEL-04-01/ScopeOfWork.md) | Retain same-change reconciliation. AC-003 concerns the seven founding localities. The later eighth locality has its own history. Test whole-undertaking coverage against the actual selected population. |
| [DEL-04-02 · Reflection and formation](../PKG-04/DEL-04-02/ScopeOfWork.md) | Preserve AC-001's accepted decisions, audit and snapshot identities. Keep the book's examples qualified. Examine whether the next team can question a method, beyond the fact of an earlier reflection. |
| [DEL-05-01 · Independent use](../PKG-05/DEL-05-01/ScopeOfWork.md) | Keep the release, inspection and recovery routes. The absence of a selected release claim in CLM-005 leaves REQ-002's protection for changed material in force. A consumer's choice remains its own. |

### What the executable parts tell us

- **Selection.** The [catalog](../../workflows/catalog.yaml) and
  [index builder](../../tools/validation/build_workflow_index.py)
  connect method packages to discovery. The [resolver](../../tools/workflow_runtime/README.md)
  selects from a declared root. App has its [own initial list](https://github.com/sgttomas/chirality-app/blob/aff41d6d0beeae58353b29f9a97e837e9d2a56fd/apps/desktop/src/workflows.ts)
  and [edition](https://github.com/sgttomas/chirality-app/blob/aff41d6d0beeae58353b29f9a97e837e9d2a56fd/apps/desktop/library.json)
  at that revision. Its list names `project-setup-retained` and `review`.
  Removing them here changes what a later adoption could supply. Their
  presence on a list says nothing about frequency of use.
- **Preparation.** [Current setup](../../workflows/project-setup/resources/current-project.md#structural-preparation)
  calls `preparation` and the shell helpers. The same entry points can
  still create the older layout. The [current helper](../../tools/scaffolding/current_locality.py)
  and [setup checks](../../tools/validation/validate_setup_crosschecks.py)
  use the [declaration reader](../../tools/deliverables/README.md).
  A change here can affect both writing and reading. The data application
  checkers and formats live [with the workflow](../../workflows/data-app-spec/WORKFLOW.md).
  They survive the withdrawal of the separate DOMAIN procedures.
- **Continuing uses.** [Test selection](../../tools/run_affected_tests.py)
  still calls the software check selector. The [manual rendering test](../../tools/publication/test_render_manual_metadata.py)
  sits with publication utilities. Removing directories on name alone
  could disable checks needed to verify the next change. The [release
  route](../../tools/release/README.md) uses the committed sources.
  A local adaptation or an application's packaged copy may be on another
  revision.
- **Evidence from change.** In the [PRD's source comparison](https://github.com/sgttomas/chirality-library/pull/86),
  five of the 25 merges examined changed software decomposition and
  project setup together. Investigate that connection when proposing
  boundaries. Co-change alone establishes neither the order of work nor
  a reason to make the two one component. No existing Library product
  structure is assumed.

### Dependencies that could change the order

At the reference revision, two disposable copies contained the same
workflows, roles and tools. One also contained the five bundled skills.
After rebuilding each index, the resolver loaded `project-setup` and its
current instructions in both. Those instructions direct the reader to
`preparation`. Selecting it separately succeeded only in the copy with
skills. **The method could be found even after a step it needs was lost.**
This comparison exercised discovery. It did not run setup.

Moving the guidance into setup solves a different problem from changing
what the old creation command does. The current criterion still requires
that command to create the old layout. Its replacement must test refusal
even in an empty destination, where writing an unwanted directory would
change no existing bytes. Account for both changes before withdrawing the
old route.

Try the same order question on a lesson that cites a retiring method.
Its reader may need the historically exact procedure or a way to carry out
today's task. Those uses require different links. Check which reading the
lesson teaches before choosing a replacement.

Other necessary inputs remain with their owners. The following are
conditions on particular uses. They make no appointments and grant no
access.

| Intended use | Input and limit |
| --- | --- |
| Judge whether someone can apply an idea without its author | A willing practitioner and agent elsewhere, a question of their choosing, permission to examine the relevant evidence and a credible alternative. No participant has been appointed by this proposal. |
| Compare a claim about a component with practice | The component's own terms and observations at an identifiable revision. If only an example can travel, mark the missing evidence. An affected person speaks for their own experience. |
| Change an interface | Affected consumers' maintained readers or fixtures and the revisions in use. When compatibility is unresolved, hold the incompatible change and continue unrelated work. |
| Preserve a historical source or retire a tool | Recoverable material, applicable licences, existing custody, a check of active uses and the holder's decision where required. An absence of references here cannot settle external reliance. |

## 7. Open issues

The [PRD questions](../../docs/PRD.md#questions-to-carry-into-the-work)
retain their original identifiers. Group 2 settled Q1 and I1. The owner then chose the preservation route in Q4.
The additional issues
below concern allocation or evidence. A missing answer limits the
dependent use. It does not turn an accepted outcome into optional work.

| ID | Subject | Decision or remaining condition |
| --- | --- | --- |
| Q1 | Mixed work, SOW-0011 and SOW-0059 | Use project decomposition for the whole and the software examinations for executable parts. Carry the outcome of this trial to DEL-06-02. |
| Q2 | Transition paths, including SOW-0020 and SOW-0066 | Before removal, the integrator establishes actual callers, shared uses and required recovery. Each affected project decides its adaptation. The owner settles changed commitments. |
| Q3 | Further means of encounter, SOW-0033 | Before investing, the owner and prospective users compare with ordinary files and direct use. No additional application is selected. |
| Q4 | Preserved lenses, SOW-0075 | The owner chose `preserved/workflows/` with guide links and no active discovery. Keep supporting tools in place. Verify preservation, resolution and affected readers before withdrawal under Q2. |
| I1 | Responsibility for shared work, SOW-0003, SOW-0025 and SOW-0065 | DEL-03-03 answers for the index builder and metadata validation. DEL-03-04 answers for disclosure checks. Section 8 assigns the account, roles and methods. Confirm actual bindings at setup. |
| I2 | Historical access, SOW-0026 | The two private-history references in the needs of DEL-02-02 and DEL-05-01 must be checked with the relevant holder before relying on them. Keep ordinary public use independent of that access. |
| I3 | Evidence in use, SOW-0047 to SOW-0050 and SOW-0079 | Identify a willing recipient, practical comparison and clearance before the trial. The integrator reports coverage and gaps. The owner judges adequacy at product acceptance. Declining an invitation is different from trying the method and finding no benefit. |
| I4 | Prior evaluation terms, SOW-0076 | Before withdrawal, the Library and Root must reconcile their respective references to the retained holdings. The external need in DEL-03-01 concerns a common format no longer required. Preserve the original transfer evidence. |
| I5 | Combined discovery, SOW-0065 | DEL-03-03 needs evidence from a reader combining origins. See [the examination limits](#10-coverage-and-decision-boundary). |

## 8. Deliverables and formation obligations

**One decision can travel through several contributions.** An author
explains why a count of zero can mislead. A maintainer makes the count
of comparisons visible. A course asks a learner to notice the problem in
a different setting. A practitioner can then surprise all three by showing
where that distinction fails. Each step has a different way to go wrong.

The [scope ledger](ScopeLedger.csv) assigns a single home to every item.
[Deliverables.csv](Deliverables.csv) gives the contribution, artifact kind,
expected instances, responsibility, size and reciprocal scope and objective
references. Read its `CanonicalID` as the project identity. `DeliverableID`
is its numeric prefix for queries, localities and all tables below. This
document is the working surface. The two CSVs are the authoritative
companion registers. Snapshots and handoffs fix decisions for recovery.
There is no derived publication or separate view of needs or progress.

| PackageID | Name | Discipline | ScopeDescription and boundary |
| --- | --- | --- | --- |
| PKG-01 | Library access | Information architecture | Find the right source and understand its standing within a selected edition. PKG-05 covers obtaining that edition. |
| PKG-02 | Maintenance practice and shared meaning | Knowledge engineering | Keep roles, the means of maintaining a holding, the earlier applicability case and the Program's authored account. The work that questions a practice belongs to PKG-04. |
| PKG-03 | Executable maintenance support | Software engineering | Supply usable commands, their limits and working checks. Withdraw the selected packages and their dedicated operations. Decisions on content stay with the authors and owner. |
| PKG-04 | Self-monitoring and reflective improvement | Knowledge engineering | Reconcile a change or a selected whole. Reconsider a practice with the owner. Keep this project's formation evidence and the reflective book. |
| PKG-05 | Independent reuse and publication | Technical publishing | Obtain, compare, qualify, render, prepare and recover editions. Integrate the smaller offering once. Release and adoption remain separate choices. |
| PKG-06 | Methods for undertaking work | Knowledge engineering | Define, divide, set up and change work. The project using a method answers for the resulting product and its own contracts. |
| PKG-07 | Data applications | Software engineering | Carry a question to an accepted specification and an independently examined build. App chooses how to offer the methods. A practitioner judges reliance. |
| PKG-08 | Teaching and evidence in use | Education | Teach a judgment and investigate what another participant can do with it. Custody of a work and permission to revise it stay at its source. |

### Where to take a change

The functions in the register identify responsibility within the Library.
Agent 0 integrates and assigns actual people or agents when work is
undertaken. No outside participant is appointed. The following are the
primary homes of the selected methods, including their examples and
resources. An operation embedded in guidance still has a tool maintainer.

| Contribution | Methods or other holding | What belongs together |
| --- | --- | --- |
| DEL-01-01 | Entry, publication indexes and catalog navigation | Readers can identify which source they have and follow it. |
| DEL-02-01 | `create-workflow`, shared roles and maintenance instructions | Role meanings, contribution, stewardship, predecessor review, recovery and custody. |
| DEL-02-02 | The three historical references and their use in the thesis and manual | Preserve qualifications and protections wherever a passage relies on this particular case. |
| DEL-02-03 | [Architecture](../../docs/SYSTEM_ARCHITECTURE.md), [Framework](../../docs/thesis/CHIRALITY_FRAMEWORK.md), thesis and attributed lens material | Keep the Program's account open to correction and preserve the lens algebra, examples and questions. |
| DEL-03-01 | Localities, contract readers, declaration queries and checks | Preserve inputs and show the coverage of a structural comparison. The receiving practitioner decides whether an input is adequate. |
| DEL-03-02 | Former evaluator | Verify historical recovery and present absence. The separate adherence tools fall under the coordinated withdrawal. |
| DEL-03-03 | Metadata, generated index and resolver | Implement the discovery contract. DEL-01-01 chooses navigation and a host decides how to present its selection. |
| DEL-03-04 | Verification routes and disclosure checks | Maintain selection, execution and failure reporting. Changes to required checks remain with the owner. |
| DEL-03-05 | Retiring packages and dedicated operations | Remove only after accounting for callers and recovery. Continuing maintainers own the shared operations. |
| DEL-04-01 | `bounded-reconciliation` | A change and what it affects, including the Library's actual localities. |
| DEL-04-02 | `reflect-on-work`, *Chirality in Practice*, Library formation | How experience can change a goal or practice and where a decision took effect. |
| DEL-04-03 | `reconciliation` | A chosen undertaking examined in both directions, including capabilities missing from every scope. |
| DEL-05-01 | `compare-library-derivations`, consumer and publication guidance | Compare an adaptation with its source. Preserve deliberate differences and choices about adoption. |
| DEL-05-03 | Transition to the reduced offering | Examine the combined selection and end this work after reconciliation. DEL-05-01 retains publication and recovery. |
| DEL-06-01 | `define-work`, `prepare-sources-and-dbm`, `software-prd`, `reverse-engineer-software`, `dependency-extract`, `construct-local-work-graph` | What is being undertaken and on what conditions. A brief can suffice. Choose the memorandum or software route only where it fits. Preserve the limits of dependency evidence in the methods and query guide. |
| DEL-06-02 | `project-decomp`, `software-decomp` | Derive the common method from the software text. Keep discipline, artifact kind and instance in one specialization and separate work and product examinations in the other. |
| DEL-06-03 | `project-setup`, `scope-of-work`, `scope-change`, `audit-scope-closure` | Establish and revise one working locality. The separate closure examination goes to someone who neither authored nor applied the amendment. |
| DEL-07-01 | `domain-knowledge-intake`, `analysis-binding`, `data-app-spec` | Domain grounds, assumptions, applicable method, independently known answers, specification, component bindings and identified resources. |
| DEL-07-02 | `data-app-build` | The builder gets the accepted specification and what its lock identifies. A missing decision goes back for revision. |
| DEL-08-01 | [Courses](../../docs/human-team-courses/README.md), teaching passages and cases | A learner can try a judgment and its limits. Historical manuals retain their edition. |
| DEL-08-02 | Comparison on another team's question | What reached the recipient, who could act or object, what it cost and what a second team could do. |

### Reasons for the boundaries

- **D5 · Keep the account distinct from its use.** The person entitled
  to revise an authored claim, the person teaching from it and the person
  challenging it may disagree. OBJ-009 requires a reader to identify each.
  DEL-02-02 protects one earlier comparison. New claims about the Program
  go to DEL-02-03. A course can question either without revising its source.
- **D6 · Preserve useful divisions.** A missing need, a preparation error
  and an unread order can all be examined on one locality. Keep their
  tools together under DEL-03-01. A wrong method origin and a missed
  verification route need different evidence. The [current toolkit boundary](../PKG-03/DEL-03-01/ScopeOfWork.md#deliverable-definition--ontology)
  lists foundations whose selection and validation it leaves unspecified.
  DEL-03-03 and DEL-03-04 take those responsibilities. The catalog's
  editorial decisions stay with DEL-01-01.
- **D7 · Separate methods from their application.** DEL-06-02 can change
  how future work is divided. DEL-04-02 still answers for this decomposition.
  DEL-06-03 keeps the reusable instructions. DEL-04-01 examines the actual
  Library localities. Each contributor owns their own scope and needs.
  One memorandum, one case or one run is an instance under its method.
- **D8 · Cut at the accepted specification.** [Binding](../../workflows/analysis-binding/WORKFLOW.md)
  supplies what a specification needs. A [builder](../../workflows/data-app-build/WORKFLOW.md)
  who has to consult design notes has exposed a defect in that handoff.
  Design adequacy, computational validity, conformance and fitness for a
  particular use each require their own evidence. Keep the two contributions
  together in PKG-07.
- **D9 · End the transition.** DEL-03-05 ends when each selected removal
  and its last uses have been dealt with. DEL-05-03 ends after the combined
  offering has been tried, recovered and reconciled in both directions.
  Unresolved losses remain visible to the owner. The finite contributions
  keep their identities for recovery. They acquire no standing review job.
  Continuing maintenance goes to the homes above and the software stewards
  below.

## Product Structure

**Q1 · Accepted for the executable parts.** The Library ships several
independently invoked tools, with common readers and contracts used in
other repositories. Show the full division and allocation here. A thesis,
a method, a course and the applications people build with them have no
Module by virtue of being in the Library. Where an authored file is also
an input contract, distinguish its content from the software that reads it.

The continuing rows describe accepted boundaries over existing tools.
`accepted` records the design decision. The existing operations still
need examination against the intended contracts.
`retiring` means only the operations dedicated to retiring uses, subject
to Q2. The rows do not authorize removal of a directory. Locations are
relative to the repository, with `tools/` implied except for paths starting
with a dot, `workflows/` or `docs/`. Where several decisions share a
directory, the responsibility column distinguishes them. Setup must
resolve the shared roots before attempting automatic routing. Present
checks select paths and suites, with consequence judged by effect.

| ModuleID | Name and responsibility | Hides | StewardPackageID | DependsOn | Runtime | Locations | Standing |
| --- | --- | --- | --- | --- | --- | --- | --- |
| MOD-01 | Declarations. Read and query local needs. | YAML interpretation, path matching, graph traversal and revision basis | PKG-03 | | Python, Git | deliverables | accepted |
| MOD-02 | Scope. Detect and validate a contract and support explicit conversion. | Format discrimination, sections, fence reading and source parity | PKG-03 | | Python | scope_of_work, validation | accepted |
| MOD-03 | Localities. Prepare and inspect selected paths. | Identity checks, safe writes and refusal | PKG-03 | MOD-01, MOD-02 | zsh, Python | scaffolding, validation | accepted |
| MOD-04 | Coverage. Compare decomposition, scope and declarations. | Markdown order recognition, coverage and exception reporting | PKG-03 | MOD-01, MOD-02 | Python | validation | accepted |
| MOD-05 | Semantic checks. Read preserved material and examine consistency. | Matrix and register interpretation against the selected format | PKG-03 | MOD-02 | Python, Git | validation | accepted |
| MOD-06 | Method descriptions. Validate roles and packages and produce the index. | Metadata parsing, eligibility, containment and navigation rules | PKG-03 | | Python | validation, workflows, .agents/skills, agents registry at repository root | accepted |
| MOD-07 | Selection. Resolve a declared origin, brief and resources. | Reference normalization and intersection of restrictions | PKG-03 | MOD-06 | Python | workflow_runtime | accepted |
| MOD-08 | Publication boundaries. Check proposed inputs and changed material. | Revision selection, disclosure and structural checks | PKG-03 | | Python, Git | validation | accepted |
| MOD-09 | Check selection. Choose and invoke applicable checks. | Profile matching, fallback and execution of selected commands | PKG-03 | | Python, Git | software_workflow, tools root for runner and profile | accepted |
| MOD-10 | Design formats. Project the supported ontology into schemas. | LinkML subset, imports and schema projection | PKG-07 | | Python | workflows/data-app-spec/formats and its sibling tools | accepted |
| MOD-11 | Specification checks. Compare design, specification and frozen inputs. | Semantic rules, gap handling, trace and lock construction | PKG-07 | MOD-10 | Python | workflows/data-app-spec/tools | accepted |
| MOD-12 | Reading editions. Render a committed text and check correspondence. | Rendering, source identity and embedded resources | PKG-05 | | Python | docs/alignment-manual | accepted |
| MOD-13 | Archive. Build and examine a complete edition. | Git object selection, member comparison, modes and integrity | PKG-05 | | Python, Git | release | accepted |
| MOD-14 | Hosted verification. Run the short and full routes and report failure. | Event, run and failure handling across the hosting boundary | PKG-03 | MOD-01, MOD-06, MOD-08, MOD-09, MOD-12 | Actions, shell, Python | .github/workflows, software_workflow | accepted |
| MOD-15 | Extract pages, drawings and tables | Source geometry, assembly and asset manifests | PKG-03 | | Python, external converters | pdf2md, drawing_extract, reporting | retiring |
| MOD-16 | Examine source extracts and equations | Review displays, flags, human decisions and their links to extracts | PKG-03 | MOD-15 | Python, browser | source_audit, equation_audit | retiring |
| MOD-18 | Derive DOMAIN and estimate material | Domain partition, aggregation, coverage and estimate exports | PKG-03 | MOD-02 | Python, shell | aggregation, decomp, domain_extract, diagnostics, reporting, validation | retiring |
| MOD-17 | Index and retrieve source material | Source database, snapshots and research packets | PKG-03 | MOD-15, MOD-16, MOD-18 | Python | source_catalog, retrieval | retiring |
| MOD-21 | Operate the earlier review lifecycle | Old control-file transitions and amendment procedures | PKG-03 | MOD-02 | zsh, Python | scaffolding, validation, query, review, coordination | retiring |
| MOD-19 | Produce DBM publications | Assembly, concordance and source supersession | PKG-03 | MOD-18, MOD-21 | Python | publication | retiring |
| MOD-20 | Evaluate a project under the former procedures | Historical inventory and scoring inputs | PKG-03 | MOD-01, MOD-02, MOD-21 | Python, shell | evaluation | retiring |

`DependsOn` gives direct reliance on a decision or contract, including
stored formats. Two current differences matter to this allocation.

- **Local identity.** The [locality helper](../../tools/scaffolding/current_locality.py)
  uses the [declaration parser](../../tools/deliverables/cli.py), as
  do the setup checks. For scope identity it parses YAML separately.
  An inline comment on the package ID passed the locality check but
  failed [scope validation](../../tools/scope_of_work/common.py).
  MOD-03 should use MOD-02's interpretation of the common identity fields.
  Keep preparation, authored identity and full contract checks distinct.
- **Method identity.** MOD-06 validates a proposed package. MOD-07
  reads the selected source under one declared root. The generator
  rejects duplicate roles and an omitted role list in a companion.
  The resolver can admit both for TASK. Preserve the documented
  [legacy reading](../../tools/workflow_runtime/README.md) for omission.
  Give shared eligibility decisions one definition and compare the two
  readers with explicit compatibility cases, including duplicates, before
  changing either. A host combining origins still needs its own trial (I5).
  Removing only the matrix builder from navigation while leaving the package
  present fails generation yet allows direct resolution, even without an
  index. Q4 must cover both routes.

An archive transports the tree as bytes. A test runner transports commands.
Neither defines the contents it transports. The nightly route reaches the
other tools through tests and the routing profile. Changing any such input
requires exercising its caller. Before withdrawing suppliers, account for their
remaining readers. The [source database](https://github.com/sgttomas/chirality-library/blob/2fb826235e1d7c859f2498bc3f6e21c31214a7b0/tools/source_catalog/build_source_database.py)
reads page text, audit sidecars and DOMAIN ledger fields. The
[equation correction](https://github.com/sgttomas/chirality-library/blob/2fb826235e1d7c859f2498bc3f6e21c31214a7b0/tools/equation_audit/process_flagged.py)
calls PDF assembly and cleanup. The [structure audit](https://github.com/sgttomas/chirality-library/blob/2fb826235e1d7c859f2498bc3f6e21c31214a7b0/tools/evaluation/audit_structure.py)
reads lifecycle controls and the [dependency audit](https://github.com/sgttomas/chirality-library/blob/2fb826235e1d7c859f2498bc3f6e21c31214a7b0/tools/evaluation/audit_dependencies.py)
calls the native query. Withdraw callers first or together with their
dedicated inputs. Preserve the native query, historical inspection and
reviewed material. These are present dependencies until withdrawal.

Hosted verification compiles the manual renderer and the nightly route
installs its dependencies. Keep both checks when retiring publication
tools. DBM publication reads DOMAIN inputs for the section map and the
cumulative supersession map from coordination. Account for these inputs
through the last publication use before withdrawing either supplier.

**Present departure from dependency order (Q2).** The separate readiness
helper under MOD-13 schedules tests at `tools/coordination` (MOD-21) in
its Python and full profiles. That path is relative to the repository
being checked. The Library archive builder does not invoke it. Before
retiring MOD-21, DEL-05-01 must establish where those profiles are used
and verify a supported route for any surviving use. DEL-03-05 must keep
the affected operation until its caller is reconciled or withdrawn.
Exercise both the plan and the receiving repository's check where used.

**Q2 also covers residual operations.** For example, test the
[manual metadata check](../../tools/publication/test_render_manual_metadata.py)
under MOD-12 even if its neighbours in MOD-19 disappear. The separate
[readiness helper](../../tools/release/README.md#check_release_readinesspy),
optional telemetry in `workflow_runtime`, profile helpers and tools with
uses outside their apparent family retain their present standing pending
a check of actual reliance. DEL-03-04 examines verification uses and
DEL-05-01 publication uses. DEL-03-05 establishes the last use before
removal. Bring a surviving use outside these boundaries to its owner
and correct the structure before withdrawal. No dormant operation
becomes an offering through this map.

## Interface Register

All entries describe the intended treatment. A single definer answers for each contract where several implementations
read it. Retiring rows name the defining sources at the reference revision.
DEL-03-05 is responsible for withdrawal.
`in step` binds to the named counterpart. `versioned` preserves earlier
readings. `frozen` preserves the relied-on record. For a named consumer,
LIB-10 applies independently of these rules. A check reports its subject,
coverage, findings and limits. An unavailable input or zero comparisons
cannot supply a passing comparison.

| InterfaceID | ProviderModuleID | Kind | Offers | MustHold | DefinedBy | ChangeRule | Standing |
| --- | --- | --- | --- | --- | --- | --- | --- |
| IF-01 | MOD-01 | stored format | `deliverable.yaml` and shared parser | Numeric binding, distinct needs, unknowns, relative paths, explicit holds and no implicit commitment | DEL-03-01 | in step with the query guide | accepted |
| IF-02 | MOD-01 | command line | Query JSON and exits | Revision, working inputs, provenance, coverage, partial errors and no writes | DEL-03-01 | in step with maintained readers | accepted |
| IF-03 | MOD-02 | stored format | Scope, historical kits and format authority | Interpret shared identity fields consistently. Preserve SOW_V1 and earlier readings. Reject incomplete, ambiguous or unauthorized mixtures. | DEL-03-01 | versioned | accepted |
| IF-04 | MOD-02 | command line | Validate, render, derive checklists or convert | Inspection preserves inputs. Conversion needs separate authority and source parity. | DEL-03-01 | in step with IF-03 | accepted |
| IF-05 | MOD-03 | command line | Package, deliverable and file checks | Explicit current creation, repeatable preservation, conflicting or old creation refused without writes, historical inspection retained | DEL-03-01 | in step with setup and IF-01 | accepted |
| IF-06 | MOD-04 | stored format | Decomposition headings, CSV fields and declared orders | Bind numeric IDs and distinguish unread syntax from examined pairs | DEL-03-01 | in step with both decomposition methods | accepted |
| IF-07 | MOD-04 | command line | Register and setup results | Identify which pairs ran and show failures, skips and recognition limits through the caller. A count alone cannot identify the pairs. | DEL-03-01 | in step with IF-06 | accepted |
| IF-08 | MOD-05 | stored format | Preserved matrices, registers and consistency inputs | Preserve original algebra, locations or their supported recovery and limits of current use | DEL-03-01 | in step with the preserved sources | accepted |
| IF-09 | MOD-06 | stored format | `agents/registry.json` and role descriptors | Identity, authority limits, explicit eligibility and role text agree | DEL-03-03 | versioned | accepted |
| IF-10 | MOD-06 | extension point | Workflow, skill and resource packages, `execution.json` | Check identities, metadata, eligible roles, command restrictions, contained resources and historical skill formats | DEL-03-03 | in step with package authoring | accepted |
| IF-11 | MOD-06 | stored format | Catalog, schema and generated index | Stable source, qualified names and discovery rules. Regenerate from sources. Keep the preserved lenses outside active discovery under Q4. | DEL-03-03 | versioned | accepted |
| IF-12 | MOD-07 | command line | Brief, policy, resolver JSON, selected sources and digests | Reject wrong origin, missing resource and retired package. Respect restrictions. Host retains enforcement. | DEL-03-03 | in step with IF-09 to IF-11 | accepted |
| IF-13 | MOD-07 | cross-repository | Selection across project, user and bundled origins | Expose collisions. Malformed higher priority blocks fallback. Test the combining reader separately. | DEL-03-03 | in step with the discovery contract | accepted |
| IF-14 | MOD-08 | command line | Read-only boundary and disclosure findings | Use identified inputs and failures. Keep sensitive material out of public results. | DEL-03-04 | in step with standing checks | accepted |
| IF-15 | MOD-09 | extension point | Check profile and suite registration | Keep supported selections, reasons and conservative fallback on unknown changes | DEL-03-04 | versioned | accepted |
| IF-16 | MOD-09 | process | Selected command invocation and result | Distinguish skipped, failed and executed checks. Profile presence conveys no permission. | DEL-03-04 | in step with IF-15 | accepted |
| IF-17 | MOD-10 | stored format | Design, pattern and specification schemas | Reproduce all projections from the ontologies. Retain versions, imports and source identities. | DEL-07-01 | versioned | accepted |
| IF-18 | MOD-11 | command line | Design and specification findings | Distinguish parse, trace, rulings, gaps and buildability even on exit zero | DEL-07-01 | in step with IF-17 | accepted |
| IF-19 | MOD-11 | stored format | Canonical specification, lock, validation and candidate manifest | Bind members, roles and hashes. Require a verifiable relative layout for build admission or refuse. Preserve the original lock. Revise as a successor. | DEL-07-01 | frozen | accepted |
| IF-20 | MOD-12 | command line | Self-contained reading edition and comparison | Match committed Markdown, basis and resources. Preserve unaffected editions. | DEL-05-01 | in step with the renderer and edition sources | accepted |
| IF-21 | MOD-13 | cross-repository | Named archive, notices and checksum | Complete committed paths, bytes, modes, links, licence and identity survive extraction | DEL-05-01 | frozen | accepted |
| IF-22 | MOD-14 | network | Hosted events, check results and failure notification | Keep required checks and failure handling under standing authority | DEL-03-04 | in step with the configured host | accepted |
| IF-23 | MOD-15 | stored format | Extracted pages, drawings and assets | Recover earlier manifests and the unchanged campaign brief | `workflows/pdf2md/CONTRACT.md` | frozen | retiring |
| IF-24 | MOD-16 | stored format | Review pages, sidecars and decisions | Keep human judgments with their holder and identifiable inputs | `workflows/equation-audit/CONTRACT.md` | frozen | retiring |
| IF-25 | MOD-17 | stored format | Source database, index and research material | Inspect readers and retention before withdrawing the producing route | `tools/retrieval/README.md` | frozen | retiring |
| IF-26 | MOD-18 | stored format | DOMAIN records, coverage and estimate exports | Historical inspection survives the end of creation | `workflows/domain-decomp/resources/contract.md` | frozen | retiring |
| IF-27 | MOD-19 | stored format | DBM sections and concordance material | Recover prior outputs without impairing working memorandum preparation | `workflows/dbm-publish/CONTRACT.md` | frozen | retiring |
| IF-28 | MOD-20 | process | Project evaluation commands and reports | Reconcile Root references and preserve transfer evidence. No successor report is required. | `workflows/evaluation-protocol/resources/contract.md` | frozen | retiring |
| IF-29 | MOD-21 | stored format | Earlier lifecycle controls and amendment inputs | Preserve committed decisions and live readers before ending old writes | `workflows/project-setup-retained/resources/contract.md` | frozen | retiring |

## Allocation

This table assigns responsibility for changing or removing software. Existing behaviour that meets its contract can be reused. Reading
a file, supplying content in an existing format, testing a command or
writing a method alone puts no code in a Module.

| DeliverableID | Where software work lands |
| --- | --- |
| DEL-01-01 | MOD-06 changes (catalog navigation) |
| DEL-02-01 | none |
| DEL-02-02 | none |
| DEL-02-03 | none |
| DEL-03-01 | MOD-01 defines, MOD-01 changes, MOD-02 defines, MOD-02 changes, MOD-03 defines, MOD-03 changes, MOD-04 defines, MOD-04 changes, MOD-05 defines, MOD-05 changes |
| DEL-03-02 | none |
| DEL-03-03 | MOD-06 defines, MOD-06 changes, MOD-07 defines, MOD-07 changes |
| DEL-03-04 | MOD-08 defines, MOD-08 changes, MOD-09 defines, MOD-09 changes, MOD-14 defines, MOD-14 changes |
| DEL-03-05 | MOD-09 removes (standalone repository discovery), MOD-15 removes, MOD-16 removes, MOD-17 removes, MOD-18 removes, MOD-19 removes, MOD-20 removes, MOD-21 removes |
| DEL-04-01 | none |
| DEL-04-02 | none |
| DEL-04-03 | none |
| DEL-05-01 | MOD-12 defines, MOD-12 changes, MOD-13 defines, MOD-13 changes |
| DEL-05-03 | none |
| DEL-06-01 | none |
| DEL-06-02 | none |
| DEL-06-03 | none |
| DEL-07-01 | MOD-10 defines, MOD-10 changes, MOD-11 defines, MOD-11 changes |
| DEL-07-02 | none |
| DEL-08-01 | none |
| DEL-08-02 | none |

### Shared changes

| ContendedModules | Contributors and treatment | What must survive |
| --- | --- | --- |
| MOD-06, two deliverables in two packages | order: DEL-03-03 > DEL-01-01 | First try the agreed representation through generator, resolver and affected readers. Only then change production navigation. Recheck both together with the selected packages. |
| MOD-09, two deliverables in one package | order: DEL-03-04 > DEL-03-05 | Establish that the selector, its shared profile and registered commands work without repository discovery. Withdraw only the dedicated command with its references. Repeat the selection comparison. |

The orders concern the stated edits. An early experiment can use copies.
Keep each removal and dependent edits together at integration. A tested
reader can precede the content change only while it still reads the
earlier content. If it cannot, stage both for one coordinated change.
Hold an incompatible change for a supported path or adapter.

- **Authored sources.** DEL-01-01 owns `workflows/catalog.yaml` and
  navigation in the entries. DEL-02-01 owns the meanings and values in
  `agents/registry.json` and the standing rules. DEL-03-03 owns the
  metadata contracts, catalog tests and generator. A package maintainer
  supplies package content. DEL-03-05 removes selected packages and
  changes the corresponding tool registry entries. Agent 0 combines
  overlapping edits once, including the relevant guidance from
  DEL-04-01, DEL-06-03 and DEL-05-01. Remove obsolete skill directions
  from the historical table without erasing the recovery references.
- **Check selection.** DEL-03-04 alone integrates changes to
  `pyproject.toml`, `tools/tools-test-routing.json`, the runner and
  hosted workflows. Check inclusions, exclusions, unknown paths and the
  full route against retained tests. Preserve `data-app` dependencies,
  manual rendering and legitimate uses of profile utilities. A change
  to a required check remains the owner's decision.
- **Derived and captured material.** DEL-03-03 regenerates the index once
  from the assembled sources of each change. DEL-07-01 regenerates schemas
  from the ontologies. DEL-05-01 checks reading editions after source
  changes. Never hand-merge those outputs. A historical example, oracle,
  human ruling or reviewed equation has its own provenance. Changing
  one requires grounds independent of the result under test.

## Examination and Integrated Path

Use [V1–V7 and the comparison in use](../../docs/PRD.md#6-how-to-examine-the-result)
at the selected revision. These are planned examinations for scope
authoring. **Repeat** identifies the part inexpensive enough to exercise
during work. **At decision** identifies the observation still needed for
the particular claim. The earlier evidence in section 6 supplies starting
cases only.

| DeliverableID | Repeat | At decision |
| --- | --- | --- |
| DEL-01-01 | Follow a question from the entry through a real reference and a missing one. | V1. A new reader of an extracted edition finds the right source, origin and limits without Git. |
| DEL-02-01 | Try a contribution and an interrupted change under the prior instructions. | V4, V5. Another authorized maintainer identifies authority, custody, checks and next action before retrying. Compare a behavioural revision blind on a failure and a working case. |
| DEL-02-02 | Trace one disputed term from an available earlier source into a current passage. | Check the three qualified references and affected editions against the original case. Hold reliance on inaccessible evidence under I2. |
| DEL-02-03 | Compare a Program claim with a named component's stated intention and actual revision. | V7. A reader separates the author's proposition from a rival account, identifies who can change each and detects an unsupported promise. |
| DEL-03-01 | Use disposable paths and the declaration fixtures for V2, V4 and V5. Compare paths and bytes after each call. | Test refusal and preservation, valid and invalid earlier kits and the recipient's view of an unread order. Inspect separate uses and coverage in the query results. |
| DEL-03-02 | Compare the earlier tree at `a000e2f4` with the current registry and imports. | AC-007 and AC-008. Recover the former evaluator in a fresh clone. The current edition runs independently and discloses no private record. |
| DEL-03-03 | Rebuild an index with no bundled skills, supply a local one, try a missing resource, stale index and wrong origin. | V1, V5. Exercise a combining reader with collisions and malformed higher priority. Try both Q4 routes, direct resolution and discovery, and historical skill checks. |
| DEL-03-04 | Select checks for known, renamed and unknown files. Try failing and unread inputs to the scans. | The maintained short and full routes still reach their intended checks. Inspect actual coverage and failure reporting under standing verification rules. |
| DEL-03-05 | Compare the previous and proposed trees for a single withdrawal. Run each surviving caller with the removed operation absent. | V5. Retired names fail as unknown. Verify historical sources, protected bytes and custody. No remaining use requires a missing command. |
| DEL-04-01 | Compare a change with its authority, affected localities and declarations. | V4. An actual correction reaches the dependent use. Check each resulting edit and each authorized no-change case against the ruling. |
| DEL-04-02 | Recover a formation decision and its exact inputs. Check a claim in the book against its cited edition. | Follow a real reflection with the owner into a changed decision or a reason to keep the practice, with its uncertainty. |
| DEL-04-03 | Try a changed claim and an untouched capability without an owner on a selected sample. | V4. Reconcile the full selected population in both directions. Distinguish refusal, silence and never having asked, stale text, absent behaviour and unapplied decisions. Check actual repairs against authority. |
| DEL-05-01 | Compare a selection with its basis, then limit and fail the comparison. Check rendered correspondence. | V6. Exercise the actual candidate archive, extraction, notices, adapter or hold and independently chosen adoptions. Apply named-reader checks at change time too. |
| DEL-05-03 | Compare one changed family with its old and proposed use, including shared tests. | V5. Try the combined offering through discovery and use. Reconcile it with DEL-04-03 before concluding the transition. |
| DEL-06-01 | Try a short brief, a changed source for a working memorandum and two uses of one input. | Exercise both software intent routes including independent examination. Use reciprocal needs, an unknown source and a technical hold to justify continuing one use while another waits. |
| DEL-06-02 | Follow one item through both methods to the proposed examination. | V4. Try each revised entry with an uncoached agent. Separate discipline, output kind and instances on a project, then work, product, order, depth and a running path in software. |
| DEL-06-03 | Form a locality without the preparation skill. Try the old empty-needs inference and read-only orientation. | V4, V5. Exercise an actual amendment. An independent closure check detects an accepted but unapplied consequence beyond the diff. |
| DEL-07-01 | Re-project schemas, check design and specification separately and try a plausible wrong binding against independent answers. | V3. Trace a new question to a buildable specification, grounded calculations and an accepted closure. Refuse a putative build on incomplete grounds. Exercise the relocated lock without its original directory. |
| DEL-07-02 | Exercise the frozen suite and trace one displayed result back to coverage, sources and assumptions. | V3. A separate author derives and an independent examiner checks the suite before the build. Challenge a correct but inapplicable result. Rebuild against independently revised tests and examine what the next user can tell. |
| DEL-08-01 | Try a lesson with a counterexample outside the original domain. | V2. The learner identifies what the earlier rule misses and explains what to do next without the author's answer. |
| DEL-08-02 | Rehearse the comparison with public material and check equivalent conditions. | I3. Examine fresh work and a later use with willing participants. Report costs, rival explanations, missing observations and who gained or lost a choice. |

**Objective checks.** The [objective table](#4-objectives-and-their-examinations)
states the comparison for each. DEL-08-02 carries OBJ-006, DEL-07-02
carries OBJ-007 through the displayed result alongside V1 and V2,
DEL-08-01 carries OBJ-008 with the later use from DEL-08-02, and
DEL-02-03 carries OBJ-009. For OBJ-001 through OBJ-005 the respective
carriers are DEL-01-01, DEL-02-01, DEL-04-01, DEL-06-01 and DEL-05-01.
Agent 0 brings the combined observations, gaps and costs to the owner.

### The first integrated path

Agent 0 can show the first result **before withdrawing a single package**.
Start from the public entry and a small declared sequence. Use the
[setup checker](../../tools/validation/README.md#setup-cross-checks-xsu)
through the instruction or caller that will present its answer. Compare
a complete order, a missing last need and an order it cannot read. Include
`>`, `→`, `⇒` and prose without an order. Ask a recipient which pairs were
compared and whether a preliminary use or a later commitment can proceed.
A green indication concealing zero pairs fails the exercise. Also try
the two orders in Allocation on a copy with both needs present. Write
one order with `⇒`, then swap which one. Both reports can show one pair
examined and no findings. Withhold the need for the unread pair.
The recipient must be able to identify exactly what was checked before
deciding what to rely on.

DEL-01-01 supplies the route, DEL-03-01 the observation and DEL-06-01
the judgment about reliance. Let the recipient try a local change and
return a counterexample if they choose. DEL-02-01 receives it. DEL-04-01
follows a warranted repair into the caller and DEL-08-01 into a lesson.
Retry the working and failing cases. DEL-08-02 seeks a later question
the authors did not choose. A rehearsal can reveal a failure. Only
another team's use can supply the evidence of transfer.

The separate V3 path can start with the [well design](../../workflows/data-app-spec/examples/gw-review.design.yaml).
At the reference revision its trace is complete, yet the design checker
reports unresolved rulings and the specification checker reports six
blocking gaps. Both commands exit zero. Use this as the negative
case. Run the standalone [design mutations](../../workflows/data-app-spec/tools/test_check_design.py)
directly. The routing profile does not invoke their
script. Also try a normative file outside the closure root. The
[freezer](../../workflows/data-app-spec/tools/freeze_candidate.py)
can verify an absolute path that fails on relocation. Before freezing
the suite, DEL-07-02 must be able to copy the admitted members at the
[locked relative paths](../../workflows/data-app-build/resources/method.md)
and verify their hashes without access to the author's tree. Return a
nonportable candidate to DEL-07-01. Take a new, accepted example
through the build and revision. Where a component is missing, take its
specification and known-answer obligation to software decomposition first. A displayed zero must allow the recipient
to distinguish no results from tested below the limit.

No coupled core is proposed. The checker can be tried against fixed
declarations, a builder against a settled specification, and selection
against disposable packages. Q2 holds an incompatible production change while experiments
remain possible. Retest those uses when an earlier input changes, including
a change to a default, a shared fixture or a generated file. Obtaining a maintained reader, finding a willing participant and
qualifying a release candidate each take additional work.
The cheap comparisons above cannot stand in for them.

## 9. What changes and when

**Amendment SCA-20261214-LIBRARY-SUCCESSOR.** [PR 87](https://github.com/sgttomas/chirality-library/pull/87)
carries the decisions and reviewed revisions. The accepted requirements
and [Group 1 manifest](successor/checkpoint_snapshots/GROUP1-20261214T063535Z/ACCEPTED_MANIFEST.csv)
bound this amendment. The [current amendment procedure](../../workflows/scope-change/resources/current-project.md)
governs propagation. No PRD edit is proposed.

### Exact amendment

1. Keep the names, numbers and disciplines of PKG-01 through PKG-05.
   Replace the earlier descriptions with section 8. Add PKG-06 through
   PKG-08. Retain all eight prior deliverable identities and their parents.
   Add DEL-02-03, DEL-03-03 through DEL-03-05, DEL-04-03, DEL-05-03 and
   every entry in the three new packages. The register gives the exact
   new boundaries and artifact kinds. The owner corrected the transition
   identifier to DEL-05-03_offering-transition. DEL-05-02 remains reserved
   for the [removed publication candidate](https://github.com/sgttomas/chirality-library/blob/2fb826235e1d7c859f2498bc3f6e21c31214a7b0/execution/_Decomposition/PROJECT_DECOMP.md#10-owner-decisions-translated-correspondence-and-open-matters).
   No existing locality is renumbered, merged or deleted.
2. Replace the predecessor's objective and scope tables with sections
   4 and 5 and the two companion files. Keep D1–D4. Relative to the
   [preceding ledger](https://github.com/sgttomas/chirality-library/blob/2fb826235e1d7c859f2498bc3f6e21c31214a7b0/execution/_Decomposition/PROJECT_DECOMP.md#4-scope-ledger-reconciled-to-the-owner-direction),
   all 35 earlier items retain their package homes. Remove the production
   links for SOW-0034 and SOW-0035. The remaining links and new supporting
   contributions are explicit in the ledger. The 45 additional items,
   four additional objectives, product structure and examinations extend
   the earlier allocation. None confers acceptance of an implementation.
3. The working decomposition edits are the three files in
   `execution/_Decomposition/successor/`. Under the current DEL-03-01,
   classify these declarative registers, their snapshot inputs and
   destination paths in [the local test profile](../../tools/tools-test-routing.json)
   and exercise the classifications and unknown fallback in
   [its tests](../../tools/software_workflow/test_tools_test_routing.py).
   These supporting edits keep the existing structural route and required
   checks. On approval, freeze the three decomposition files
   with the decision, manifest and handoff under that directory's
   `checkpoint_snapshots/` and set its `_LATEST_GROUP2.md`. Keep all
   earlier snapshots and live pointers intact.
4. For Group 3, Agent 0 prepares the independently examined version in
   the same candidate area. Incorporate the decisions, audit findings,
   corrected standing and exact links for the destination. Bind the
   predecessor links to `2fb8262` so they cannot turn into self-references.
   Preserve the section 8 anchor used by the existing entry. Present the
   reviewed destination text and any outstanding exceptions before
   changing the accepted basis.
5. Only on final acceptance, freeze Group 3 in the same series, set
   `successor/_LATEST_ACCEPTED.md`, install the reviewed three files at
   `execution/_Decomposition/` and update its `_LATEST_ACCEPTED.md` to the
   new evidence and predecessor recovery. Remove only the three superseded
   working copies in `successor/`. Check installed bytes against the reviewed
   destination, links, manifest, coverage and the entry. Earlier formation
   pointers and the original amendment records retain their historical
   subjects. No additional publication or setup is part of this edit.
6. With that change of basis, Agent 0 and the maintainer of DEL-02-03
   reconcile the sentence about the Library in [thesis §4.3.6](../../docs/thesis/04_architecture.md#436-product-structure-beside-the-work-breakdown)
   and the [glossary](../../docs/thesis/glossary.md) entry for product
   structure. Both currently say the Library has none. Attribute that
   fact to the preceding allocation. Point to the successor's executable
   parts and distinguish their accepted design from what setup has
   actually installed. Include those two passage changes in the Group 3
   examination and conditional writes. Check both against the installed
   basis and preserve the earlier editions and their citations.

### Propagation after final acceptance

For the eight earlier scopes, resolve old cards and section references
against the [previous allocation](https://github.com/sgttomas/chirality-library/blob/2fb826235e1d7c859f2498bc3f6e21c31214a7b0/execution/_Decomposition/PROJECT_DECOMP.md)
until revised. A new entry in the register may have no locality yet.
Use the register for the allocation and check the actual files for setup.

Agent 0 routes the following work to the named local owners under
[current setup](../../workflows/project-setup/resources/current-project.md).
For each of the eight entries below use `scope-of-work` in `REVISE` mode.
The later writes for a locality are its `ScopeOfWork.md` and
`deliverable.yaml` only. Align basis, objective and scope references with
the registers, then revise the named outputs, boundaries, checks and
uses. Keep the earlier criteria in force until their authorized revisions
take effect. Retain every unaffected protection. Distinguish the earlier
O, R and A citations from the new LIB and V references.

| Existing owner | Change to carry, together with the protections in section 6 |
| --- | --- |
| DEL-01-01 | Retain OUT-001 to OUT-003 and AC-001 to AC-007. Direct CLM-003 to the earlier case or the Program account as appropriate. Split query and selection needs. Bind the unknown generator to DEL-03-03 when its scope supports the use. Distinguish proposed work from actual locality links. |
| DEL-02-01 | Carry role meanings, metadata and method authorship, review and custody. Transfer reusable scope authoring and amendment guidance to DEL-06-03 while keeping how to revise a method here. Bind index and metadata checks to DEL-03-03. Preserve CLM-003 and the custody cases. |
| DEL-02-02 | Bound OUT-001 and OUT-002 to the identified case and affected readings. Keep external history explicit, AC-001 through AC-004 and the professional and adoption limits. Refer new architecture claims to DEL-02-03. |
| DEL-03-01 | Retain declarations, queries, localities, semantic and comparison checks. Transfer resolver behaviour, guide and associated fixtures to DEL-03-03 and verification foundations to DEL-03-04 with relevant paths, checks, interface needs and usage obligations. Remove only the obsolete adherence-format need. Amend CLM-002, OUT-003, REQ-001 and AC-001 as below. Keep AC-002 through AC-007 protections on their respective operations. |
| DEL-03-02 | Replace the obsolete production attribution in OUT-004 and OUT-005 with SOW-0026 and the I4 boundary. Replace CLM-006's present retention assertion with retention at the transfer revision and the coordinated withdrawal. Preserve REQ-010 to REQ-012 and AC-007 and AC-008. Map the current recovery passage in the tool registry. |
| DEL-04-01 | Preserve the seven founding localities in OUT-003 and AC-003 as historical subjects. Examine the selected successor localities, needs and actual change separately. Retain the bounded method and its invocation in setup, with the reusable setup route in DEL-06-03. Refer whole coverage to DEL-04-03. |
| DEL-04-02 | Replace the stale SOW-0034 assignment with the exclusion, carry the new formation under OUT-001 and AC-001 and preserve every accepted basis. Retain the reflective role passages, book, application and qualifications. |
| DEL-05-01 | Retain all five outputs and AC-001 through AC-009. Bind the unknown public scan to DEL-03-04. Preserve external history, earlier editions, the rendering checks and REQ-002 on each affected interface even with zero selected qualification claims. |

Use `INIT` for the 13 new entries only where a contract is absent. Form
the numeric localities without writing blank scopes. Each owner authors
real needs after the scope exists using `dependency-extract`. Transfer
paths and checks with their uses, including the in-workflow tools and
publication sources. Take each of the existing 61 needs to its actual
reader. Keep distinct triggers, unknowns, technical holds and custody.
Replace I1 bindings only where the new supplier's scope warrants them.
The two orders in Allocation require distinct needs. DEL-01-01 needs
the tested representation from DEL-03-03 for a catalog edit. DEL-03-05
needs evidence from DEL-03-04 that the surviving commands will still
work when repository discovery goes. Check all changed localities,
references, coverage and orders, query their neighbours and follow
actual consequences with an independent `audit-scope-closure`. Compare
the IDs read with the full selection. The checker can skip a pair
whose receiving declaration is missing. Phase hints name occasions,
so the checker cannot infer a numeric sequence from them. A successful
query cannot resolve I2 through I5.

At setup place the accepted Product Structure, Interface Register and
Allocation in `execution/PRODUCT_STRUCTURE.md`. DEL-04-02 carries the
formation basis. DEL-01-01 names the maintained file beside the
decomposition in the development entry. Preserve accepted evidence,
record settled roots and examine changed interfaces through the standing
review. Any change of steward returns to the owner. These entry and
structure edits are deferred to setup.

### Conditions for implementation

- **Current preparation.** DEL-06-03 takes the useful preparation guidance
  into setup, including the difference between an empty needs list and
  a decision that nothing is needed. Give software activation a bounded
  read-only orientation without executing discovered code or inferring
  permission. Keep independent closure and remove the older lifecycle
  procedures from both change methods. Test retained callers without the
  skill, the old parent or the optional orientation method before removal.
  Replace setup's `audit-dep-closure` call with the bounded query and
  the interpretation in DEL-06-01. Follow the old setup reference into
  scope authoring. Include the references to `review` in scope authoring
  and reconciliation.
  DEL-04-03 must repair the latter before or with withdrawal, even though
  the whole-Library trial follows reduction.
- **Creation.** DEL-03-01 first substitutes refusal without writes for
  the legacy creation requirement and its matching criterion. Apply the
  new examination to both empty and occupied destinations, comparing
  directories and file bytes. Only then change behaviour. Keep `--current`
  explicit, check repeated calls, including empty files, and preserve
  historical readers, including earlier skill checks at DEL-03-03.
  Preserve independent historical fixtures before removing their creator.
  The [reader tests](../../tools/scaffolding/test_scaffold.py)
  currently call that creator. Show equivalent identity, malformed-input
  and preservation coverage on fixed older kits. Retain the snapshot
  checks in the same suite.
  A failed check between the decision and implementation is an open
  departure. No conversion follows from a read.
- **Authority and evidence.** Before evaluation retirement DEL-03-05 and
  Agent 0 verify Root's own reconciliation of the earlier reference
  against [the transfer state](https://github.com/sgttomas/chirality-library/tree/a5357795a0def7b0ee4ae69e45903285807718db).
  Preserve the earlier evaluator at `a000e2f4` separately. No need for a
  shared format survives. Before removing PDF tools compare the campaign
  brief byte for byte, establish custody of reviewed equations and verify
  access to prior evidence. Preserve snapshot and pointer helpers while
  any accepted route, including this one, uses them.
- **Selection.** DEL-03-05 applies Q2 to each operation and the Q4
  decision to the catalog and lens move. Compare with the 70 starting workflow
  identities. Retain the 21 above and preserve `semantic-matrix-build`,
  `lens-register` and `semantic-lensing` together with their resources,
  algebra and tools outside active setup. Retire precisely the other 46
  and the five bundled skills. Exercise actual callers, including teaching
  references and historical retrieval, in the same change. A historical
  citation needs the relevant edition. A current instruction needs a
  working step. DEL-05-01 supplies the change-specific consumer comparison.
- **Learning.** DEL-06-02 takes the order questions from this division
  into the common-method trial. DEL-04-03 tries the revised reconciliation
  on the reduced Library, following retained paths back to commitments,
  including ones no change query found. DEL-05-03 checks the combined
  result against the selection and repairs. DEL-08-02 needs a willing
  practitioner and agent, permission to use their evidence, a recipient
  and comparable subsequent work. Preserve the difference between no
  participant, no discernible benefit and evidence against a practice.

## 10. Coverage and decision boundary

| Field | Final allocation |
| --- | --- |
| Revision | 2026-12-14, SCA-20261214-LIBRARY-SUCCESSOR, Group 3 on the [corrected Group 2 basis](successor/_LATEST_GROUP2.md) |
| ScopeItemCount | 80 comprising 70 IN, nine OUT and one TBD. All 13 requirements and V1–V7 have in-scope references. |
| PackageCount and DeliverableCount | Eight flat packages. 21 deliverables including eight prior identities and 13 additions. Two of the additions end with the transition. |
| ObjectiveCount and UnmappedObjectives | Nine objectives, zero unmapped. |
| UnassignedScopeItems and ScopeItemsWithoutDeliverableMapping | Zero without a home, zero IN without a deliverable. Ten boundaries have a home only. |
| ContextEnvelopeCounts | Two S, three M, 16 L and zero XL. Each L is worked by its stated case or operation, with the integration examination retained. No separate context register. |
| ModuleCount and InterfaceCount | 21 modules, 29 interfaces including seven retiring boundaries. Zero ModulesWithoutSteward and zero InterfacesWithoutOneDefiner. |
| ContendedModules | MOD-06 and MOD-09, both treated in Allocation. Zero ContendedModulesWithoutTreatment. |
| OpenIssuesByType | Two product questions Q2 and Q3, three evidence questions I2, I3 and I5, one coordination question I4. Q1, Q4 and I1 are settled. |

**I5 · Combined discovery (SOW-0065).** The [discovery contract](../../workflows/README.md)
specifies precedence across roots. A single project root can index
and resolve a supplied skill with none bundled. That trial cannot show
how a combining reader handles two sources. DEL-03-03 must identify and
exercise that reader or an independent fixture for V1. DEL-05-01 must
still exercise each affected consumer's maintained reader or fixture
under LIB-10. Until then, leave combined behaviour unverified.

**Downstream use.** The [final decision](_LATEST_ACCEPTED.md) controls
handoff to setup. Q2 still constrains the transition. Q3 authorizes
no further interface. I2 through I5 limit the stated uses. This division
does not establish that the product has been implemented, verified,
accepted, released or adopted.
