---
name: thesis-04-architecture
description: Chapter 4 — Architecture.
metadata:
  kind: explanation
  surface: reference
---
# Chapter 4 — Architecture

## 4.1 Overview

The architecture begins with a relationship: a person pursues a purpose through
work whose meaning, grounds and consequences must stay understandable as agents
contribute. The environment mediates that relationship. It shapes what
participants can find, what they can do and which differences become visible,
so an environment matters even when it appears to consist only of prompts, files
and ordinary tools.

The Library's architectural proposal is to make those mediating means available as
shared, revisable artifacts and operations. Participants can examine a
method, challenge an instruction, repair a query or retire a duty using the same
practices they use to produce applications. This capacity is generative: work
can improve its own means without requiring an orchestration fixed in advance
for every piece of work.

Revision stays within the bounds of authority and evidence. An agent that
discovers a burdensome rule does not thereby gain the right to change the
owner's commitments. A change to a representation does not settle what its
subject means. The Library must support adaptation without letting its ability to edit
its own machinery become a claim to define its own purpose.

Three relationships organize the architecture: work and its representation,
responsibility and permission, and a contribution and the result that consumes it.

## 4.2 The Foundational Decision: Current Artifacts and Derived Views

### 4.2.1 The Graph Model

A representation is useful when it makes a relationship available to the next
participant without pretending to replace that participant's assessment. A need
is especially important: it states why one contribution matters to another. A
record that states only that two objects are linked loses the condition that
gives the link its practical meaning. Recording a global completion label can
hide the fact that one consumer's need is met while another's is not.

In the Library's [current setup method](../../workflows/project-setup/WORKFLOW.md),
a deliverable has a locality. `ScopeOfWork.md` states what it must achieve
and how its adequacy will be examined. `deliverable.yaml` identifies the
deliverable, its needs and relevant code paths, with optional check
references. The consumer declares a need on its supplier. Tools derive
reverse links and graph views.

The products of the work live where they are made and used. They may be
source code and tests, a calculation, a drawing or a publication such as
this one. The earlier `Work/` folder is absent from this convention.
Historical `Design/` and `Work/` references retain their source-revision
meaning.

The graph represents declared relationships; it is not the work itself. A need
can name a deliverable, an external supplier, a document, a package or an
unresolved target. A condition may require interpretation that no schema check
can perform. Cycles can represent mutual interface development or other
legitimate relationships; their presence alone does not establish an impossible
execution order. Selected planning baselines can be DAGs without requiring every
useful relationship to be a DAG edge.

The current query interface provides `neighborhood`, `impact`, `touches`,
`dag-diff` and `check`. Its results identify their observed basis and show
what is unknown, but they do not mark a deliverable complete or infer acceptance
from a merge. The consumer declarations remain the sources, and no generated
progress register is committed as a competing representation.

### 4.2.2 Why the Artifact Choice Matters

The artifact is a shared object around which disagreement can become specific:
participants can point to a condition, compare a revision, or identify a missing
source. This does not externalize all understanding, but it supplies a subject
stable enough for interpretation and action to continue across time and between
participants.

Plain, versioned artifacts support direct inspection, meaningful diffs, stable
references and recovery of committed versions. They also let agents use ordinary
file and Git tools instead of relying on a separate coordination service. Keeping
the current meaning in the deliverable reduces the number of places that must
be reconciled after a decision.

These are advantages of the chosen arrangement, not properties that only files
have. A database-backed application can also preserve provenance, versions and
attributable decisions. Conversely, a Git repository can contain misleading
claims, incomplete history or inconsistent declarations. A commit identifies
recorded content, but it does not establish that the content is correct, that
the record is complete or that every represented human act is authentic.

Purpose and authorization can arise in the conversation. Applications have
operational state, and domain engines maintain models and results in their own
stores. The grounds needed for a particular use must be accessible and
sufficiently identified. Versioned files serve that requirement for development;
other stores serve their adopted application contracts.

### 4.2.3 Scope and Limits of the Filesystem Commitment

Repository commitments, designs and dependency declarations live in files.
Execution services may hold process state, requests, credentials under their
custodian, caches and recoverable session data. Domain applications own their
canonical models and numerical results. These stores serve different purposes,
and the existence of one does not authorize it to override another.

Derived indexes and caches can improve access when their basis and invalidation
behaviour are understood. There is no philosophical requirement to forbid them.
The design concern is whether a reader can identify what a result is based on,
where current meaning is maintained and how divergence is resolved.

Git preserves committed history, but it does not automatically preserve unsaved
work, external services or every input to an analysis. So recovery requirements
must be stated for the operation in question rather than assumed because a
repository is present.

## 4.3 Entity Model and Domain Ontology

### 4.3.1 Project Hierarchy

The Library owns shared components in their functional locations: `agents/`,
`workflows/`, `.agents/skills/`, `tools/`, `.github/workflows/` and shared
references. It has an [accepted PRD](../PRD.md) that defines its commitments
and an [accepted decomposition](../../execution/_Decomposition/_LATEST_ACCEPTED.md)
that allocates its work to deliverable localities under its own `execution/`.
A shared edit begins from its purpose: the
[development entry](../../AGENTS.md#chirality-library-development-entry) leads
from that purpose, or from changes already committed, to the deliverables the
edit bears on, rather than generating a new decomposition for each change.

The [project entry convention](../../workflows/project-setup/resources/project-entry.md)
gives the person starting an agent a way to establish which project and
instructions it has entered. The initial prompt directs it to the checkout,
its identity and the standing instructions. Those instructions name the
applicable authority, selected Library and means of locating the work.
That order matters when two copies of a workflow have the same name.
A branch can contain a faithful copy of a method that the project has
since changed.

Each project determines what it adopts. A message between projects conveys
a need or a finding. The receiving project determines its effect under
its own authority. The Engine and SWBPIPE use the layout below. The
[App entry](https://github.com/sgttomas/chirality-app/blob/2c3a89ed3373319a94e8a31075131a3c4d798b1a/AGENTS.md)
makes its use conditional on a decomposition. A template in the instructions
is weak evidence that the corresponding objects exist.

```text
<project-root>/execution/
└── PKG-nn/
    └── DEL-nn-nn/
        ├── ScopeOfWork.md
        └── deliverable.yaml
```

Packages group deliverables. The flat layout makes navigation predictable, but
it is not a claim that every domain has a naturally flat ontology. An intended
work product is distinct from the folder used to manage it: its code lives in
the project's code locations, and several deliverables can be relevant to the
same code.

Development, examination and acceptance remain distinct activities even when
they concern the same deliverable. Their meaning comes from the
work, evidence and applicable acts.

### 4.3.2 Stable Identifiers

Package and deliverable identifiers provide references that survive ordinary
text changes and help tools join declarations. In the active layout they follow
`PKG-nn` and `DEL-nn-nn`. A stable identifier does not establish that a
deliverable's meaning is unchanged: a scope revision can preserve identity while
changing a commitment, and that change still requires the appropriate authority.

Code-path mappings express relevance, not exclusive ownership or fulfilment.
An unmapped path produces a partial answer; it is not evidence that the change
has no consumers, nor a reason to start a repository-wide metadata exercise.

### 4.3.3 Deliverable Content and Its Home

The two current artifact types divide responsibility without claiming that
all useful content fits a closed schema:

| Artifact | Purpose | What it does not establish |
|---|---|---|
| `ScopeOfWork.md` | Intended result, commitments and acceptance criteria | That the result exists or is accepted |
| `deliverable.yaml` | Needs, conditions and useful code/check pointers | Completion, suitability or an execution schedule |

A decision changes the text it governs. The PR describes the change, its reason,
checks and unresolved matters; Git retains the earlier text. Sources and
references remain where they help the work rather than in compulsory mirror
files. A record is justified by a concrete consumer, acceptance requirement or
recovery need.

The [scope method](../../workflows/scope-of-work/WORKFLOW.md#what-a-scope-says)
makes the four perspectives explicit. Purpose and traceability locate the
contribution. Ontology defines its outputs and boundary. Epistemology
states properties by which someone could recognise an adequate result.
Praxeology identifies the actions and examinations that could establish
those properties. Axiology says which improvement to prefer and what it
must preserve. A matrix connects the commitments to expected evidence.

These are promises about an examination still to be made. A scope can name
a decisive check that nobody can run. It can also prescribe a check that
passes a wrong implementation. In the first case the team needs a means
of examination. In the second it needs to understand why the criterion
admits the wrong answer. Neither difficulty warrants rewriting the scope
to describe whatever the existing implementation happens to do.

### 4.3.4 Structural and Dependency Views

A concrete traversal starts with an affected project deliverable and its
`neighborhood`. Each need it returns identifies a source file and index. The
agent reads the condition and the relevant supplier material rather than
treating the supplier's presence on main as fulfilment. If the work changes that
condition, the consumer declaration changes; reverse links are derived again. An
`impact` query then selects downstream relationships for investigation. This
sequence keeps one declaration while supporting several useful views.

The package tree supports composition and navigation; the dependency graph
supports investigating inputs and consumers. Neither view alone determines what
can safely proceed. The tool can show that two deliverables have no recorded
dependency, while their implementations still share a file, a memory budget or an
unresolved interface.

`impact` follows declared downstream relationships, including non-gating ones,
and identifies candidates for examination, not an automatic list of invalidated
work. `dag-diff` compares declarations against an identified baseline, but it
does not accept the new graph. Ordinary authorized dependency updates need no new
acceptance ceremony unless they change a reserved commitment or baseline.

### 4.3.5 The Four Structures

The tree, graph, relationship network and attention discussed in Chapter 3 are
complementary perspectives:

- **Tree:** what the work is made of at a useful level of detail.
- **Dependency graph:** which contributions need which inputs and conditions.
- **Relationship network:** sources, decisions, shared concepts and other links
  relevant to interpretation, including those outside execution order.
- **Attention:** the activity through which a participant selects, relates and
  synthesizes what matters for the question in hand.

Attention is not another mandatory stored graph. Nor must every relationship
be extracted into metadata before work can proceed. A machine-readable link is
useful when a real query needs it; otherwise a clear reference in the relevant
design may suffice. These views assist reckoning and human judgment without
capturing all situated understanding. For software, a further structure
describes the product rather than the work (§4.3.6).

### 4.3.6 Product Structure Beside the Work Breakdown

A package groups deliverables. Two deliverables can require changes to
the same code even when neither uses the other's output. The
[software decomposition method](../../workflows/software-decomp/WORKFLOW.md)
therefore examines the [parts of the product](../../workflows/software-decomp/resources/product-structure.md)
alongside the division of work. Either proposal can expose a difficulty
in the other.

Its **Modules** name the parts of the product. A Module hides something that
can change without the rest changing, such as how results are stored or how
calls cross a process, runtime or trust boundary, and has one steward package
that answers for what its interfaces say must hold. The **Interface Register**
lists, under each Module, the interfaces that need a row: the public contracts
and stored formats the intent names, boundaries between processes, runtimes or
repositories,
extension points, and contracts that are versioned, kept in step with something
outside or frozen. A freely changing in-process surface needs a row only when it
is contended or carries an invariant another package relies on. Each registered
interface has exactly one definer. **Allocation** records, for each deliverable,
the Modules its work is planned to land in, by writing product code there or by
defining one of their interfaces, and whether it defines, adds, changes or
removes. It records `none` for deliverables that do neither. A Module is
**contended** when more than one deliverable changes it or removes from it, when
several add to it without an extension point, or when a deliverable from
outside its steward package does anything to it other than add through one. A
contended Module, and a shared non-product file that many deliverables will
edit, such as a manifest or a common fixture, receives a treatment: an order in
which the deliverables change it, an extension point defined before others add
through it, a provisional interface that a named deliverable later reconciles,
examination of a single outside change in the review the project already
requires, or a cost stated for the human to accept, subject to the proportion
described next. A Module or interface
remains a design proposal until the human accepts it, and it justifies no scope
item.

The form follows the undertaking. A product of one Module has no Allocation; its
Product Structure section names the deliverable that builds the Module, where
it is not yet built, and each treatment with the deliverables concerned. Where the human states that the work
will proceed one deliverable at a time, treatments are omitted until a second
lane is about to start, and Allocation is still written unless the product is
one Module.

The structure is kept rather than delivered: no deliverable has it as an
output. Where the decomposition states one, setup places it in one file the
project's agents read before choosing work, by default
`{EXECUTION_ROOT}/PRODUCT_STRUCTURE.md`; records each Module's code locations,
as they are settled, as directory or package roots; and turns each treatment into needs of the
deliverables concerned
([current project setup](../../workflows/project-setup/resources/current-project.md)).
Package activation then follows the treatments that apply before deciding which
deliverables may be worked together
([package activation](../../workflows/project-setup/resources/package-activation.md)).
The [Library's earlier allocation](https://github.com/sgttomas/chirality-library/blob/2fb826235e1d7c859f2498bc3f6e21c31214a7b0/execution/_Decomposition/PROJECT_DECOMP.md)
described the work without a product structure. Its
[successor](../../execution/_Decomposition/PROJECT_DECOMP.md#product-structure)
also identifies the software decisions behind the Library's tools.
For example, locality preparation and scope validation both interpret
scope identity. The allocation identifies who answers for agreement
between the two.
Check the project's actual setup and tools before relying on it.

The structure answers a question the dependency graph cannot. Section 4.3.4
noted that two deliverables with no recorded dependency may still share a file
or an unresolved interface. Allocation exposes the overlap the decomposition
plans, where deliverables are expected to land in the same Module or to edit
a shared file listed beside the contended Modules, before integration
discovers it. It records planned landing, not actual writes:
package activation still examines the deliverables' actual need conditions and
write ownership before they are worked together. Each deliverable remains a
whole capability; a Module is never a unit of work.

## 4.4 Work, Evidence and Acceptance

### 4.4.1 Conditions of Work

Availability, suitability, examination and acceptance concern different
relationships. A supplier may be usable for one consumer while inadequate for
another. A review may cover one revision or purpose, while acceptance identifies
a person's particular commitment. These distinctions guide action through their
actual conditions and evidence. [Appendix E](appendix_e_development_history.md)
records how this representation of work developed.

### 4.4.2 Actions and Authority

The current operating model separates ordinary action from reserved decisions.
Agents can investigate, implement, examine, repair and integrate within the
owner's authorization and the host's permissions. Changes to commitments or
acceptance criteria, releases, risk acceptance, explicit holds, and changes to
repository settings, branch protections or required checks remain owner
matters, except where an applicable owner delegation is recorded in the
instructions. The repository's standing Git grant lets agents commit, push,
open, update and merge pull requests within authorized work, after the
verification it requires and with required checks green on the exact head. It
also says who merges. In outline, the Agent 0 of the session that opened a pull
request merges it after the review its change requires; a Type 1 that the
owner started directly reports its pull request ready to the Library's Agent 0.
Where the owner works with that Type 1 alone and no Agent 0 holds the project,
it holds that perspective and merges under the grant. The grant
excludes protection bypasses, history rewrites, force pushes, permission
changes and releases ([AGENTS.md](../../AGENTS.md#standing-git-grant)). A merge
is not acceptance for professional reliance.

Human judgment is situated, committed engagement throughout the work. It shapes
purpose, distinctions, evidence and what the person will stand behind. An
acceptance is one expression of that engagement, not its entire content.
Neither a lifecycle transition nor a record can exercise judgment for the person.

### 4.4.3 Stage Gates and Useful Checkpoints

A project can require an accepted baseline, a release decision or another
checkpoint that matters. The purpose, subject and authority of such a checkpoint
must be clear. But those needs do not justify a human gate at every internal
agent handoff or ordinary implementation step.

So the current architecture permits project-specific checkpoints while rejecting
a universal development lifecycle. A tool may enforce objective
preconditions for an operation; passing them is evidence about those conditions,
not permission to claim professional approval.

### 4.4.4 Observable Facts Instead of Stored Progress

The question “what can proceed here?” draws on current conditions, available
inputs, relevant checks, in-flight changes and resource constraints. It is not
answered by a single stored status. A file's presence may establish availability
but say nothing about whether it contains the required interface. A passing
check establishes only the behaviour it exercises under its tested conditions.

Agents assess suitability using these facts and report uncertainty when it
matters. This assessment is part of their reckoning; it does not transfer the
person's accountable judgment to the query tool or agent.

### 4.4.5 Warrant and Revision

A claim's grounds, its examination and the reliance accepted on it can change
independently. A citation can be irrelevant; a reviewed claim can later be
contradicted; an authenticated result can be wrong. Several claims in one
artifact can have different grounds and limits.

The operative questions are what supports the claim, whether that support is
appropriate here, what remains uncertain, and who accepts which reliance.
Answering them requires grounds that can be inspected, not a second obligatory
lifecycle register.

## 4.5 Roles and Responsibility

### 4.5.1 Structural Overview

Roles answer a risk in collective work: a needed responsibility can disappear
between individually completed assignments. Someone must preserve purpose,
someone must make intent concrete, and someone must connect contributions into
a result. Naming those responsibilities makes the gap discussable, but it does
not follow that each needs a separate person or process.

The Library describes five contributions within three working relationships. Each agent loads its own role text once, at the start of its
session ([AGENTS.md](../../AGENTS.md#how-agents-are-organised)):

| Role | Relationship | Contribution |
|---|---|---|
| HELP_HUMAN | Agent 0 | Purpose, alignment and continuity with the owner |
| HELPS_HUMANS | Type 1 | Make intent concrete through design |
| WORKING_ITEMS | Type 1 | Own implementation, assignments and integration |
| TASK | Type 2 | Carry one bounded assignment through ordinary repairs; no delegation |
| INTERLOCUTOR | Type 2 | A seldom-used second opinion for Agent 0 on a consequential decision |

Agent 0 attends to the whole project with the owner. If the owner works
with a single agent and no other holds that perspective, that agent does.
A Type 1 agent carries an undertaking in a thread of its own, at the
same level as Agent 0. The owner can work with it directly. A Type 2
agent is a child of the agent that assigned it work. It reports back
to that agent and cannot delegate. Where the host cannot start a new
thread, a child assignment would change the relationship.

These distinctions matter when the owner redirects one contribution.
The agent working on it may understand the change before the person or
agent integrating it does. Carrying the consequence back to the
integrator and Agent 0 is part of the work. Adding another agent to the
conversation would give no assurance that the revision reached the
dependent work.

Within the owner's direction, the agent carrying an undertaking chooses
how to divide the work. The assignment identifies the role, objective,
grounds, access and write limits, review, integrator, reserved decisions
and route back. The contributor returns a result with evidence, limitations
and any necessary next action. The assigner inspects the artifacts. A
return can be delivered promptly and still fail to answer the question.
The contributor remains responsible for ordinary repairs. A person's
accountability for reliance is a different relation.

The INTERLOCUTOR is opt-in. In a session the owner opts in, Agent 0 keeps one
as its child for the life of the session and brings it consequential proposals
while its advice can still change them. It advises Agent 0 only and is not
consulted on pull requests or in review rounds. Agent 0 keeps the decision: the
advice needs no sign-off, changes no reserved choice, hold or required check,
and does not replace independent review
([INTERLOCUTOR](../../agents/AGENT_INTERLOCUTOR.md)).

### 4.5.2 Authority Properties

A role describes responsibility, while the assignment and host determine the
available tools and write scope. HELP_HUMAN is not intrinsically read-only.
TASK's no-delegation rule remains a deliberate role boundary, but a TASK can
report to its caller an opportunity to divide work without creating another
hierarchy.

No role grants a right to override an explicit hold or make an owner-reserved
decision. Conversely, ordinary refinement of a design within authorized work is
not automatically a reason to escalate. The escalations that are relevant
concern commitments, shared assumptions that matter, interfaces outside the
assignment or a reserved choice.

### 4.5.3 Classification and Capability

The Library separates responsibility, method selection and authorization. The role file
states what contribution is being made, the selected workflow supplies a method,
the assignment identifies the authorized work, and the host supplies the actual
capabilities. None can silently stand in for another: a workflow name cannot
grant writes, and a broad host capability cannot widen the assignment.

Type numbers identify responsibilities, not model assignments or levels of
intelligence. Skills and workflows are methods selected for the work. A host's
ability to spawn agents does not itself authorize TASK to delegate, and a
permissive role description cannot expand a read-only host.

The repository resolver represents this distinction when it constructs policy.
Its [implementation](../../tools/workflow_runtime/resolve_workflow.py) explicitly
states that it reports policy rather than acting as a sandbox, so a host must
actually enforce the relevant permissions. An App release has its own adopted settings; repository role changes do not silently amend them.

## 4.6 Write Scope and Containment

### 4.6.1 Assignment-Specific Scope

A writing assignment needs a usable boundary: the intended changes, affected
objects and prohibited areas. How precise it must be depends on the operation.
A code change may span source, tests and a design note; it need not fit one
folder merely because the older role catalog assigned folder-based categories.

Missing authorization does not imply unrestricted writes, and explicit read-only
conditions remain in effect. Where a tool accepts paths, normalized containment
and symlink handling are concrete implementation concerns, separate from the
agent's willingness to follow instructions.

### 4.6.2 Shared Work and Protected Objects

Contributors working at the same time should write to separate targets, or one
owner must integrate the shared changes. A read-only review can overlap
production when its basis remains clear. Independence in the dependency graph is
an opportunity to investigate whether work can run concurrently, not proof that
shared writes or resources are absent.

Domain applications add stronger object-level restrictions. The adopted
product boundaries (`sgttomas/chirality:docs/PRODUCT_BOUNDARIES.md`, private archive) reserve protected domain changes
to the declared engine-controlled path. The domain engine in that account owns the canonical model state, but this is authority over storage and operations, not a guarantee of
engineering truth. Applicable proposal, validation and human-acceptance
requirements remain product contracts, and removing repository record duties
does not remove those contracts.

### 4.6.3 What Can Be Enforced

| Mechanism | Bounded contribution | Limit |
|---|---|---|
| Assignment and instructions | State objective, scope and prohibited actions | Following prose is not guaranteed |
| Resolver and schema validation | Reject malformed declarations and some escaping paths | Do not inspect every real effect of an arbitrary command |
| Host permissions | Restrict actions on the enforced execution path | Depend on implementation and coverage of alternative paths |
| Domain operation validation | Check specified model constraints before application | Does not establish all physical or professional adequacy |
| Review and targeted checks | Detect selected errors and assess evidence | Can share assumptions or miss unexamined failures |

This allocation is more precise than saying that instructions themselves create
fault containment. A claim that a property is enforced needs an identified
mechanism, its coverage and appropriate evidence.

### 4.6.4 Fault Containment and Its Costs

Containment can limit the consequences of an error, but path separation alone
does not isolate shared assumptions, resource exhaustion or misleading outputs.
Worktrees reduce some write conflicts, but they do not make integration automatic.
Additional layers can also create stale permissions, waiting and duplicated
state. Their value must be assessed against the failures they address and the
burden they impose.

## 4.7 Commitments, Design Hypotheses and Evidence

### 4.7.1 Three Kinds of Claim

The analysis distinguishes:

1. **Normative commitments:** what responsibility and values the work
   chooses to preserve, such as attributable human acceptance.
2. **Design hypotheses:** how an arrangement is expected to serve those
   commitments, such as identifying the exact subject of an acceptance.
3. **Observed outcomes:** what inspection, tests or use establish about a
   particular implementation and basis.

An acceptance commitment does not prove that a SHA-binding mechanism is sufficient
for it. A successful test of that mechanism does not establish that the person
understood the subject. Appendix A retains the historical identifiers for
comparison and points to adopted product contracts where they still apply.

### 4.7.2 Assurance and the Limits of Layering

Examination is justified by the claim that matters to a consumer. Its purpose is
to expose a mistake that matters or establish a missing ground, not to certify
that work has passed through enough reviewers. A contribution can be consistent
with its test suite and still inherit a mistaken premise shared by every test
author. The basis of agreement sometimes needs examination more than another
instance of agreement does.

Instructions, deterministic checks, host enforcement and human examination can
complement one another, but they can also share the same mistaken premise.
Merely counting layers gives no assurance that one failure cannot compromise the
result.

Verification is chosen according to consequence and detectability. Routine
reversible changes can be inspected or exercised; ordinary implementation
receives a focused check. A high-consequence change, judged by its effect rather
than by where its files sit, receives targeted regression checks and an
independent reviewer who runs the decisive comparison at the reviewed commit
rather than relying on the author's record. In the Library such changes include
those affecting numerical meaning; persistence or destructive file operations;
permissions, standing authority or shared role meaning; credential, boundary or
leak scanners; interfaces or schemas that consumers read; and publication or
release tooling. A release is checked through qualification of the actual
release candidate and remains an owner act
([AGENTS.md](../../AGENTS.md#verification-and-authority)).

In the Library at the [December basis](08_implementation.md#856-december-source-comparison),
the author exercises the change at the proposed revision. A fresh reviewer
examines the candidate and its grounds independently. One round is usual.
Blocking findings can lead to repair and one fresh check of the failures.
The integrator then deals with remaining questions within authority.
Ending the rounds waives no check or reserved decision.

The [short hosted check](../../.github/workflows/governance-harness.yml)
runs on pull requests and on the integration branch. The
[full suite](../../.github/workflows/nightly-full-suite.yml) runs on that
branch on dispatch and on a nightly schedule, subject to the rule for a
previous pass at the same head. The [standing Git grant](../../AGENTS.md#standing-git-grant)
governs failures on that branch and overlapping changes of high consequence.
The timing matters. A successful short check on the candidate cannot
supply the broader evidence expected later on the integrated revision.

The cost of control belongs in this assessment. Repeated records and checks can
consume the attention needed for substantive examination. Conversely, a cheap
numerical oracle that consistently passes can remain valuable because it detects
a failure that matters and would otherwise stay silent.

## 4.8 Coordination and Continuing Ownership

The relationship developed in the
[introduction](INTRODUCTION.md#iteration-as-learning) has an architectural
consequence: a correction must reach its actual consumer. A revised method needs
an adoption path into the App; an engineering finding needs a path back to the
relevant model, operation or design criterion. The Library's sources and queries support
that investigation, while the receiving application owns its operations and
checks. A shared source establishes neither adoption nor domain adequacy.

The [illustrative support-arrangement revision](WORKED_EXAMPLE.md) follows that
relationship across physical intent, operation, calculation, alternatives and
choice. It supplies no measured numerical result or proof of implementation.

### 4.8.1 Contributions Rather Than a Spawning Chart

Ownership through repair connects production to consequences. An author who
leaves at the first return can shift interpretive work onto a reviewer or
coordinator without making that shift visible. Continuing ownership preserves
context while another perspective examines the result. The relevant division is
between contribution and scrutiny, not necessarily between every production step.

General coordination across contributions is carried by the repository's
instructions and role texts rather than by a workflow of its own. An assignment travels whole,
so that its recipient has the purpose, basis, write boundary, integrator, review
and reserved choices it needs; a return leads with the result and its evidence,
so that the assigner can check it against the artifacts
([AGENTS.md](../../AGENTS.md#how-agents-are-organised)). WORKING_ITEMS owns the
integration of its undertaking and TASK a bounded contribution to it. For
package-based work,
[package activation](../../workflows/project-setup/resources/package-activation.md)
derives the undertaking's work graph, sizes concurrency to the budgets
contributors share, serializes overlapping writes and reconciles the result
with the affected scopes before integration. An agent
can carry several responsibilities when the work permits. Separate contributors
are useful for parallel lines of work, different expertise or independent
scrutiny; creating the largest possible agent tree is not itself an outcome.

Independent work need not wait behind an unresolved branch, but shared writes,
resource limits, review capacity and integration costs can still justify
sequencing. These are properties of the work, not universal serial or parallel
defaults.

### 4.8.2 Continuity and Recovery

Continuity concerns whether what remains to be done is understandable.
Transcribing everything cannot guarantee it: a large history may leave the next
participant unable to identify the current question. A current source and a
precise unresolved condition can preserve more useful continuity than a
chronology of every action.

Continuity comes mainly from current artifacts, the conversation, tool queries
and the existing change history. The current instructions add no recovery notes
or handoff chains to these. For interrupted work, the participant who resumes
establishes the usable result, its open conditions, who holds it and what
release or recovery is authorized, from the actual state of the work and current
authority rather than from history alone
([AGENTS.md](../../AGENTS.md#holding-changes-and-recovery)).

A participant who resumes the work does not gain the earlier participant's whole
situated understanding by reading a file. Recovery must be tested against an
actual task: can the participant identify the current objective, basis,
unresolved matters and next authorized action without repeating or losing work
that matters?

### 4.8.3 The Working Cycle

Consider a change to a reusable workflow. The producer locates its package and
actual consumers, follows `create-workflow`, edits the method and rebuilds the
workflow index when its consumed metadata changes. An affected App bundle is
updated only where the product actually adopts the changed source. Examination
then follows that connecting path. Merely posting a notice neither updates the
consumer nor establishes what it will execute.

The same principle governs review. A reviewer needs the actual candidate, the
applicable source basis and the existing evidence. A stale synopsis, a prior
preview or an inherited statement that a test passed cannot replace inspecting
the claim at issue. A source correction reaches the governed text and the
affected implementation, while valid unrelated evidence remains usable.

The current repository cycle is to establish the objective and authorization,
locate affected artifacts, query inputs and consumers, do and examine the work,
update current meaning where necessary, and return the usable result. Ownership
continues through ordinary repairs and integration. The agent stops when the
agreed result is established rather than inventing administrative closeout.

The cycle can proceed under standing authority and does not require a human
confirmation at each iteration. An unresolved owner-reserved decision pauses the
affected action, while independent authorized work can continue.

### 4.8.4 App Exemplar and Domain Application

The Library produces and revises reusable meanings and methods. The October App exemplar made workflow authoring itself available for
investigation. Its users could develop, try, inspect and improve methods. It provides
a first exemplar whose subject is close to the Library's own work, but that does not
make the Library the App's executable runtime or oblige every product to adopt the same
process arrangement.

SWBPIPE is an instance of the approach in a particular category of application.
Physical and analytical models, operations, numerical results and
engineering interpretation introduce meanings that a general authoring App
cannot supply. Human and agent entry points are intended to reach common domain
operations. Their correctness belongs to the application, not to the Library's
methods.

So the transfer preserves selected relationships rather than a complete software
topology. The [App case](08_implementation.md#851-operative-perspective-the-app)
examines hosting and workflow authoring; the
[engineering case](08_implementation.md#852-evaluative-perspective-piping) examines
piping-domain instantiation. A shared kernel gives them an orientation, but it
does not discharge either application's evidence obligations.

Successive App versions illustrate how an application is re-derived from a
current PRD. Requirements constrain the result, while prior implementation,
failures, useful interactions and supplier changes inform the design. The Library helps
make those sources accessible, but it does not mechanically compile them into
one correct application. The Library's [product boundaries](../PRD.md#23-boundaries)
identify App v3 and Runtime as frozen. Recovering their earlier sources
does not reactivate their development.

The [December comparison](08_implementation.md#856-december-source-comparison)
also requires care with the word *engine*. The Chirality Engine supplies
agent interaction to an application. A piping solver implements a physical
idealisation. A project application can define which rate applies to an
offer. Access to the latter two through an agent tool would establish
neither their domain rules nor authority to change them.

### 4.8.5 A scratchpad within the application

Consider a possible development of the applications examined here.
A practitioner works with an agent in a familiar, flexible part of the
application. It might be a spreadsheet, a drawing, a three-dimensional
model or several linked views of the same work. Call this part the
*scratchpad*. The proposal is to let the practitioner and agent develop
a working interface there, try it on the work at hand and revise it in
the same application while the question is still before them.

The practitioner can point to a result, move a column, select two items
in a model or show what should happen when one input changes. The agent
can compose a view from the application's catalogue, connect it to the
selected objects and offer another way to examine them. A change the
practitioner can try immediately gives both participants much more to
discuss than a description of a future screen. It also exposes the project
to a risk if an exploratory action can alter work already in use.

#### What gives the application its identity?

Consider three arrangements for reading a piping result. A table orders
the reactions by magnitude. A drawing shows their locations. A model
shows their directions. A user should be able to move between them and
still establish which support, load case, solve and model state a value
belongs to. An older result can remain available without being presented
as current. Section 8.5.6 describes the underlying requirement in SWBPIPE.
The linked views proposed here are illustrative.

An application has an identity for its practitioners partly through the
distinctions they can depend on across changes of presentation. A
*primitive* in this account is a part the application offers for
composition under a specified contract. Reading a result for a particular
solve, comparing two identified offers and making a working copy are
examples. A primitive can have a visible control or operate behind several
different controls. The word is relative to the person composing the tool.
The implementation of a single primitive can be substantial.

An *invariant* states what must remain true across specified operations.
For example, repricing a working copy must leave the issued offer
unchanged. The application can protect that property at the point where
it records changes. Hiding an edit button in one view would leave the
other routes to the same operation unexamined.

#### Which part supplies which capability?

| Participant or part | Contribution envisaged in this design |
|---|---|
| Practitioner and agent | Demonstrate the need, build and vary an example, propose alternatives and discover limits together. |
| Application | Define domain objects, operations and their permitted effects. Supply components for examining and changing those objects. |
| Chirality Engine | Connect the application's tools and the person's interactions to the selected agent harness within the capabilities of that version. |
| Agent harness and interface renderer | Provide the means to generate and present an interface where supported. The application may supply some of these means itself. |

The allocation can change. A supplier might eventually provide most of
the machinery for composing views. The application would still need to
give an issued offer its meaning and protect it across every route that
can change a working price. One test of the proposed separation is
whether a firm can replace the renderer and still recover its earlier
comparisons and apply its own rules.

#### Where the catalogue ends

Sometimes a new arrangement of existing parts suffices. Sometimes the
agent must write additional software. A table grouped by discipline may
require only another view of existing data. Pricing by discipline when
the product knows only a single rate changes the calculation and may
require new stored inputs. An agent could develop and try the additional
code against a copy of a case while the practitioner works. Admitting
that operation to the shared application raises questions about the
meaning of old records, permissions, failure and continued support that
a successful demonstration cannot answer.

The distinction follows the effect of the change. Even a layout change
can remove the only visible qualification on a result. Conversely, a
new rendering implementation may preserve every relevant property.
[Section 7.6.5](07_se_design_analysis.md#765-examining-a-composition)
examines what the team would have to establish.

This is an architectural proposition. The application records in
[Chapter 8](08_implementation.md) identify the capabilities and evidence
available at particular revisions. They supply no demonstration of this
complete activity or commitment to deliver it in any named release.

## 4.9 Assignment and Result Interfaces

### 4.9.1 The Assignment

An assignment can be the conversation. It needs enough purpose, context,
boundaries and expected result for its recipient to act. Reusable tools may need
strict schemas, but that does not make every agent brief a fixed parameter table.
The current repository requires a dispatched brief to be given in full in the
dispatch and to refer to repository sources, avoiding hidden instruction sets in
scratch space or host-side persona files.

Identical inputs do not guarantee equivalent model outputs, so repeatability
claims must identify the actual execution and assessment conditions. Missing
information is handled according to how much it matters: report a real blocker,
investigate an uncertainty that can be resolved, and continue unaffected work.

### 4.9.2 The Result

A return gives the result location, checks, material findings and unresolved
choices. Contributors inspect returns through the host's actual completion
mechanism. A separate return file, receipt or tool-root snapshot is not a general
requirement.

Some outputs need durable records: an accepted artifact, numerical evidence,
recoverable operation outcome or release package. Their form follows the
consumer's need. Machine-generated execution history can be useful for debugging
and recovery without requiring agents to duplicate it in authored summaries.

### 4.9.3 Historical Preservation and Current Meaning

Current documents are edited in place when their meaning changes. Git preserves
committed versions, while selected tags identify baselines and recovery points.
A tag that records an owner decision must accurately identify that decision, but
creating the tag is not the decision itself.

What is retained depends on the actual consumer, acceptance or recovery need.
Identifying the version that was relied on and recovering an interrupted action
are different needs and may require different mechanisms. [Appendix E](appendix_e_development_history.md)
records the snapshot convention used during development.

## 4.10 Summary

The Library's architecture joins current artifacts, selective access to methods,
bounded tools, continuing ownership and appropriate examination. Its immediate
result is a usable environment for producing work and for revising that
environment itself. The architecture keeps need, availability, suitability,
execution, outcome and acceptance distinct without requiring a separate status
system to stand for each.

The four perspectives become practical questions along these paths: what object
or commitment changes, what supports the change, how it reaches its consumer,
and whether its benefits justify its consequences and costs. Agent reckoning
can carry out substantial work within this arrangement; human judgment remains
situated commitment throughout the work.

The App and SWBPIPE test different receiving contexts. The Library's success does not
establish their usability, numerical adequacy or professional suitability.
Likewise, a productive application does not prove every shared procedure useful.
The relationship supports mutual examination while leaving each claim with its
actual subject and evidence.
