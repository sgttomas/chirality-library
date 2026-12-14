---
name: thesis-07-se-design-analysis
description: Chapter 7 — Systems Engineering Design Analysis.
metadata:
  kind: explanation
  surface: reference
---
# Chapter 7 — Systems Engineering Design Analysis

## 7.1 Introduction and Method

Systems engineering offers methods for architecture, configuration management,
verification, safety, requirements, control, formal analysis and human factors
[CITE:INCOSE2023]. Their value depends on the problems they help resolve.

The analysis compares the [Library's commitments](../PRD.md), its
[operating instructions](../../AGENTS.md) and the methods discussed below
at the [December basis](08_implementation.md#856-december-source-comparison).
The earlier CI selection reference belongs to the October case (§8.4.2).

Instructions are not formal verification. A completed checklist does not
establish complete review coverage, and several controls may share the same
failure. Each mechanism needs evidence appropriate to the claim made for it.

## 7.2 Architecture and Structural Design

### 7.2.1 Layered Separation of Concerns

The current arrangement separates three concerns without prescribing one physical
layout for every application:

- **Authority:** what the person has authorized and what remains reserved.
- **Responsibility:** who maintains purpose, produces a contribution and integrates
  the result.
- **Information and execution:** where current meaning is maintained, what tools
  reveal, and what the host actually permits.

HELP_HUMAN may write within its assignment and host permissions. Agent 0 can
carry work directly, and TASK remains a bounded executor that does not delegate.
The arrangement of roles serves the responsibilities of the work, while the
assignment a person gives and adopted policy establish authorization.

Where the line falls between instructions and product content also depends on
context. Repository instructions can be changed through authorized work in
the Library; they are not universally immutable. An application's bundled instructions
have an adopted product basis and must not be silently changed merely because a
repository role file changed.

### 7.2.2 Modularity and Encapsulation

A deliverable locality is a useful unit for maintaining commitments and needs,
in its `ScopeOfWork.md` and `deliverable.yaml`. It holds no implementation
files: code, tests and other artifacts live in the project's code locations,
and the locality's code paths show their relevance without claiming exclusive
ownership. Nor does a locality represent an isolated module. Shared code can
serve multiple deliverables, and one contributor can own a coherent undertaking
across several localities. Where a software decomposition states a product
structure, its Modules, each hiding a decision that can change without the rest
changing and each with one steward package, are the units of encapsulation.
Where there is an Allocation, it exposes where deliverables are planned to land
in the same Module (§4.3.6).

So modularity is assessed by the burden of change and integration,
not by folder count alone. A clear local condition may reduce the investigation
needed; an artificial boundary may instead require several synchronized edits.
Concurrent writes that do not overlap help integration, but they do not
establish that the contributors' assumptions are compatible. One participant
retains responsibility for the shared result.

### 7.2.3 Interface Contracts

The current development interfaces include the assignment, ScopeOfWork, technical
design, consumer-owned dependency conditions and executable tool contracts,
and, where a software decomposition states a product structure, the Interface
Register, in which each registered interface has exactly one definer; a freely
changing in-process surface is registered only when it is contended or carries
an invariant another package relies on.
Machines can check them to different degrees: YAML syntax and path containment
are checkable, but whether an input meets a condition can require
interpretation.

Compare the [October App architecture](https://github.com/sgttomas/chirality-app/blob/032725d32b67e117b8e1fb2b5fa9aa47b30de12e/docs/ARCHITECTURE.md)
with the [Engine's product definition](https://github.com/sgttomas/chirality-engine/blob/09f698a5d86f69344c5dee1abe65bc0d89526905/docs/PRD.md).
Both have to relate what a person can do in an application to the
capabilities of an agent supplier. An application can delegate that
connection to a shared library. It still has to determine what it means
to apply an operation to its own objects. That decision belongs with the
domain contract and must survive a change of supplier.

## 7.3 Configuration Management and Baseline Control

### 7.3.1 Version Control as a Development Record

Git identifies committed versions, supports comparison and preserves recoverable
history while those objects remain available. PRs supply the reasons for a
change and the evidence from its verification. Current documents are edited in
place rather than copied into a new run folder after every action.

Git records committed content. Unsaved changes, external inputs, host state and
a person's actual engagement require their own evidence where relevant. The
configuration needed to reproduce or examine a particular result must be
identified and recoverable.

### 7.3.2 Identifying the Subject of Acceptance

A commit or content digest can identify the subject of a decision. That can
keep a reader from confusing an accepted revision with a later one, but it does
not establish that the named person made the decision or understood its subject.

What an acceptance means also includes its scope and purpose. A SHA-binding
contract applies where an adopted product requires it; this analysis does not
amend that contract. For ordinary development, a changed commit does not itself
require the owner to approve every unchanged commitment again. The
current authority and the consequences of the change determine what must be
examined or decided.

### 7.3.3 Change Impact and Staleness

A dependency query can reveal affected consumers, but it cannot conclude that
every consumer is invalid merely because an upstream file changed. A change to
the implementation may preserve the required interface, while a small change of
wording may alter a critical condition.

So the active model returns relationships and observable facts rather than
propagating a maintained stale flag. Agents investigate relevant effects within
their assignments. Changes to a reserved commitment, acceptance or risk go to
the owner. This preserves useful impact analysis without requiring a person to
triage every transitive edge.

### 7.3.4 Preservation Without Routine Copies

Git recovery and selected tags preserve committed versions. Retaining anything
more is justified by what the consumer needs, including evidence that is relied
on and uncertain operation outcomes.
[Appendix E](appendix_e_development_history.md) records the development of this
policy.

Some evidence must still be preserved: a relied-upon analysis basis, a release
package or the outcome needed to recover an interrupted operation. The
requirements for retaining such evidence follow that use. Neither universal
snapshots nor universal deletion is an adequate policy.

## 7.4 Verification and Validation

### 7.4.1 Decomposition and Integration

The V-model is useful as a reminder to connect requirements with the evidence
needed to examine the integrated result [CITE:INCOSE2023]. It does not require
that all design proceed down a completed hierarchy before implementation begins,
or that every upward integration step become a separate human gate.

A current ScopeOfWork identifies intended results and acceptance criteria.
Implementation, use and review can reveal inadequate assumptions or missing
requirements. Authorized refinements update the relevant design, while changes
to reserved commitments require the owner to decide. This feedback makes the
relationship iterative rather than a one-way derivation.

### 7.4.2 Checkpoints by Consequence

Section 4.7.2 describes how the Library distributes examination across
a change, integration and release. A useful test of that arrangement is to
ask when the team would first learn of a consequential failure. If the only
test of a calculation runs after several consumers have adopted it, the
team may discover the error correctly and still have to recall their work.
Moving the test earlier helps only if the representative inputs and a
credible comparison are available then.

The same issue arises on a project. A team can review a proposed sequence
while a supplier's date is uncertain. It cannot rely on that review to
answer whether the supplier has undertaken to meet the date. Scheduling
another examination of the sequence cannot settle the missing commitment.

### 7.4.3 Coverage and What It Measures

Coverage needs a stated subject. Lines exercised, requirements linked, dependency
rows migrated and numerical cases checked measure different things, and none of
them is a complete measure of whether the product is adequate.

When dependency declarations are transformed, source-row accounting and
comparison with an identified graph basis can detect relations that were lost or
altered. An independent examination of their meanings adds evidence that
the conditions were preserved. Neither examination establishes that the original
declarations captured every real dependency. Chapter 8 evaluates the bounded
case evidence.

Whether a check survives depends on the consequential failures it can detect,
its cost and overlap, and whether failure would otherwise become visible in
time. A low recent failure rate is not by itself a reason to remove a cheap
numerical oracle. Repeated checks of unchanged applicable inputs are not
inherently more informative because they occur in another session.

### 7.4.4 Traceability for an Actual Question

Useful traceability lets a participant move from a claim or proposed change to
its relevant source, assumptions, consumers and checks. It need not be represented
three times in a ledger, a dependency row and a context mirror.

The current artifact model puts each condition where it is used and derives
reverse links. A source pointer helps inspection, but it does not validate the
inference. Where a question cannot be answered from the declarations, the gap is
reported and investigated. The architecture cannot promise complete traceability
merely because every populated field conforms to a schema.

## 7.5 Safety and Reliability Engineering

### 7.5.1 Fault Containment

Host permissions and domain-operation boundaries can reduce the effects of
mistakes. The assurance they give concerns the actual execution paths they
govern. An
instruction to remain in a folder is different from a path check, and a path check
is different from a sandbox restricting the effects of arbitrary commands.

The [workflow resolver](../../tools/workflow_runtime/resolve_workflow.py)
constructs policy and rejects invalid declarations; it explicitly is not a
sandbox. That distinction keeps a narrow test result from being presented as a
complete argument for containment. Safety analysis must consider unsafe
interactions as well as component failures [CITE:Leveson2011].

### 7.5.2 Failure Visibility

An unknown outcome, missing input or contradicted claim must remain
distinguishable from success. Visibility depends on detecting and reporting the
condition; an instruction to expose uncertainty does not guarantee it. Product
operations also need to distinguish refusal, non-execution, successful
application and lost acknowledgement when those distinctions affect recovery.

A failure can be harmless in one context and matter in another: a missing
optional reference can permit a partial query, while a missing numerical input
may require refusal. The response follows what the condition means, not a
universal rule that every unknown either blocks everything or can be ignored.

### 7.5.3 Context Boundaries

An identified input basis makes examination possible, but a closed brief cannot
remove the priors a model has learned or establish that the agent used only
intended information. A claim of complete context isolation requires an
execution mechanism and evidence that goes beyond checking that metadata is
present.

The current repository supplies the full assignment in the dispatch, keeps
instructions in repository sources, and retrieves additional material according
to the task. Privacy and access limits remain enforceable host or product
boundaries. Task context can change as relevant discoveries are made, without a
new routine ceremony to seal it.

## 7.6 Requirements Engineering

### 7.6.1 Decomposition and Allocation

Consider two instructions from the same proposal lead. *Prepare the
estimate and schedule* names work on a project. *Give us a tool that keeps
them consistent when a rate or scope changes* names work on the means of
executing projects. Either can expose a mistake in the other. They call
for different accounts of what will be delivered.

The [project method](../../workflows/project-decomp/WORKFLOW.md) divides
the authorised project scope into packages and deliverables. The estimate
may need quantities from a discipline and a calendar from planning. Their
suitability depends on the use. Quantities adequate for comparing options
might be inadequate for procurement. The person deciding what to issue
needs to know which use was examined.

For new software the [requirements method](../../workflows/software-prd/WORKFLOW.md)
first establishes direction with the human. The first decision can be
present in the original instruction. The second concerns the complete,
independently examined product requirements document (PRD), the portions
accepted and any remaining exclusions or conditions. A person can agree
that the tool should preserve issued offers and reject the proposed
treatment of revised rates. An author who takes the initial request as
acceptance of that treatment has decided something the person never saw.

When an existing product supplies the starting point,
[successor inquiry](../../workflows/reverse-engineer-software/WORKFLOW.md)
also examines actual behaviour, failure and use. Recovering the earlier
behaviour and agreeing to require it of a successor are different acts.
The examined text, the person's words, the included paths and the revision
that carries those texts into use let a later team establish which act
occurred. A technical contract can specify how a boundary works without
acquiring the authority to extend the intent.

[Software decomposition](../../workflows/software-decomp/WORKFLOW.md)
then asks the human to settle the basis, the proposed division with its
findings and the audited whole for downstream use. The method permits a
combined sitting for small reversible work under its stated conditions.
Each decision still has a subject. A team can accept the requirements
and find the proposed division unworkable because the first deliverable
could only be tested after the last one. A trial with an outside tool
can disprove a premise of the division before any code is written.
Changes during integration matter if the files that would enter use differ
from those examined. The [contract](../../workflows/software-decomp/resources/contract.md)
requires that comparison and preserves partial acceptance and holds.

The work breakdown assigns contributions. The product structure identifies
what the parts of the software hide, where their contracts are defined
and which contributions would change the same parts (§4.3.6). The
estimate and schedule of the project need not be the names of two
software modules. Both may depend on a single definition of a working
calendar. Giving each discipline a separate implementation could introduce
a disagreement that neither discipline's local test would expose.

### 7.6.2 Traceability Views

A requirements-to-deliverables view can be generated when an actual review needs
it. Its value lies in answering whether a commitment has an implementation and
a suitable basis for examination. The Library scope method requires a
matrix connecting outputs to expected evidence. In other settings a direct
reference or a query may answer the question.

Missing mappings remain visible. Tool output should not make a partial mapping
look like a claim of completeness.

### 7.6.3 Acceptance Criteria and Re-Derivation

A PRD does not compile deterministically into an application; it leaves design
choices that must be informed by the owner, supplier capabilities, prior defects
and actual use. App v4 supplies an operative setting in which purposes, selected
useful behaviours and actual supplier interfaces must become working application
paths.

A new implementation should be assessed for the learning it retains as well as
for its speed. If it repeatedly loses valuable behaviour or rediscovers earlier
failures, its derivation from the PRD has not preserved enough of the work's
knowledge. Changes to criteria remain the owner's attributable decisions;
evidence from implementation can motivate those decisions without making them
automatically.

### 7.6.4 What setup has to make possible

[Project setup](../../workflows/project-setup/resources/current-project.md)
gives the accepted work local commitments, needs and means of examination.
An informative way to challenge an examination is to describe a wrong
implementation that it would pass. Consider a fee comparison that silently
recalculates the issued offer at today's rate. A screen and a report that
both use that calculation will agree. The requirement to recover the offer
calls for comparison with the amount actually issued. If the proposed
check examines agreement alone, the team has found a defect in the
examination before implementing the comparison.

The [development environment](../../workflows/project-setup/resources/software-activation.md)
is part of this argument. Suppose a module moves and a check still lists
the former build units. The old build may remain available in a cache.
A passing run could concern a product nobody now proposes to deliver.
The team needs to establish which units the check examines, how it deals
with obsolete outputs and whether a change reaches the intended test.
An enforced dependency boundary, a working route through the parts and
a deliberate example of a forbidden change answer different questions.

Enabling that work consumes resources. The software method provides for
proposing it with the division of work and tracing it to accepted scope.
A useful check can justify a proposal. It cannot authorise its own cost
or add a product capability. Project instructions, training and the
actual means of building and testing the product together determine what
the next contributor can accomplish.

### 7.6.5 Examining a composition

Suppose the application offers a reader for an issued fee, a reader for
a proposed fee and an operation that subtracts two amounts in the same
currency. All three may meet their contracts. If the user selects a
different project while the second read is outstanding, the screen could
subtract the issued fee of one project from the proposed fee of another.
Both numbers would be genuine. The difference could be quite plausible.

The missing condition belongs to the relationship between the operands.
The team has two distinct arguments to make.

* **Preservation through a sequence.** If the issued offer is intact
  initially and every operation available to the composition preserves
  it, then a finite sequence of those operations preserves it. The
  argument depends on covering all actual writes, including effects of
  new code, shared references and concurrent writers.
* **Validity of a comparison.** Each reader can return exactly the
  requested record without knowing what the other reader returned.
  Someone must establish that both results belong to the comparison the
  person is looking at. A comparison between projects can itself be
  useful, but it is a different request.

For the second claim, try two projects with similar prices. Change the
selection before the first response arrives and deliver the responses
out of order. Examine what the user can copy, save or export during the
change as well as what remains on screen at the end. A final screen that
corrects itself can leave a wrong figure in a report already sent.

When an agent supplies a new operation, the team has to revisit any
argument that depended on the former set of operations being exhaustive.
A credible examination includes an old case the extension must preserve,
a new case it must handle and a case in which the available information
is insufficient. The [pricing example](WORKED_EXAMPLE.md#developing-the-comparison-while-using-it)
shows how the practitioner can supply all three.

Authority to try a method on a working copy may already fall within the
estimator's assignment. The firm decides whether to adopt the tool for
a range of projects. In the example the proposal lead alone can
authorise issue of the offer. Each decision concerns a different
subject. A useful prototype may be discarded at the end of
the inquiry. Where the practice is worth retaining, the same example
can inform the requirements and the work of supporting it (§7.6.1).

## 7.7 Control and Feedback

### 7.7.1 The Working Loop

Reading the work as a feedback loop remains useful: establish an objective, act,
inspect the result, compare it with what is needed and correct. The actor need
not change at each step. Sustained ownership keeps an agent with the ordinary
repairs and integration that make its contribution usable.

This is an analogy to control, not a demonstrated control-theoretic model with
proven convergence. The objectives, available information and even the relevant
state description can change as work reveals new conditions.

### 7.7.2 Observables and Objectives

Useful observations include whether an operation applied, which check ran, what
an input contains and which consumers declare a need. The objective is a usable
result under the applicable conditions. A progress label measures only the
classification asserted; it does not establish that result.

Completed work needs evidence tied to its actual purpose. The owner
must be able to understand what was achieved, what remains uncertain and what
reliance is being proposed. A dashboard can assist that understanding but cannot
replace it.

#### When an estimate becomes a plan

The [integrated estimate and schedule method in Library 3.11.0](https://github.com/sgttomas/chirality-library/blob/library-v3.11.0/workflows/integrated-engineering-estimate-schedule/WORKFLOW.md)
asks for one account of the work from which different readers can examine
hours, price, handoffs and resource use. A missing rate can leave an
estimable number of hours unpriced. Dropping those hours from the schedule
would convert an uncertainty about price into an unwarranted claim about
capacity. Entering a zero rate instead would leave the hours visible but
understate the fee.

During execution a discipline may revise its remaining effort. The planner
needs to know which earlier work is still usable, what must be repeated
and which reviewer is available when the result is due. The estimator
needs to know which hours attract which rates under the agreement.
Revising the forecast need leave the issued offer unchanged. A change to
the contractual scope goes to the parties authorised to decide it. An
agent that finds a discrepancy can put these consequences before them
without changing the agreement in order to balance the forecast.

Here the separation between work definition and planning protects the
question the team needs to ask. Is a date implausible because the
schedule omitted a review, because the estimate omitted the reviewing
effort, or because the promised scope itself has changed? A common
identifier helps trace the work. Only a comparison with the discipline's
actual obligation can distinguish those explanations.

### 7.7.3 Feedback Across Contributors and Sessions

A contributor can continue independent work while a related branch is unresolved.
Coordination becomes necessary where results affect shared assumptions, interfaces
or writes. The host's completion mechanism delivers returns, and the integrating
participant examines them and settles how they relate to the whole.

Conversation and current artifacts support continuity. Recovery is a
practical property to test after an interruption, not a guarantee that a handoff
file supplies. A replacement participant may need to re-establish context even
when the preserved facts are accurate.

### 7.7.4 Authority and Stopping

Human authority does not imply that confirmation is required at every control
cycle. Standing authorization permits ordinary work to continue. An explicit
hold or reserved choice stops the affected action. Completing the agreed result
is also a stopping condition; agents should not invent records to prolong
closeout.

Judgment remains the person's situated, committed engagement throughout the work.
The agent's planning, evaluation and adaptive action are reckoning within the
assigned authority. A stronger capacity for reckoning can change what
supervision is suitable without itself transferring judgment.

## 7.8 Specification and Formal Methods

### 7.8.1 Stated Properties and Their Grounds

A value commitment, a procedure and a property of a tool each require a
different argument. A named rule needs precise scope and an actual enforcement
mechanism before it can support a formal claim. Adopted product contracts apply
through their current sources. [Appendix A](appendix_a_invariant_catalog.md)
preserves the catalogs as a developmental comparison.

### 7.8.2 Preconditions and Postconditions

Executable tools can check explicit preconditions and report well-defined
outcomes. The deliverable checker, for example, tells malformed metadata apart
from relationships that are well formed but unresolved. So a successful
structural check means something narrower than “all needs are met.”

Agent assignments can state expected results and conditions, but stating them in
prose does not give stochastic execution guaranteed postconditions. The
resulting work must be inspected or tested as appropriate. A claim of formal
proof would need a specified model, assumptions and an actual proof, not a table
of intended behaviours.

### 7.8.3 Types and Interpretive Limits

Types reduce ambiguity at particular interfaces. The active YAML schema rejects
invalid identities and malformed fields while preserving unresolved suppliers.
Legacy formats can remain documented for adopted consumers without defining
current development behaviour.

The older labels `FACT`, `ASSUMPTION`, `PROPOSAL` and `TBD` are useful distinctions
in some reviews; they are not an exhaustive, mutually exclusive ontology of every
claim. A proposal can contain supported facts and untested assumptions. Checking
a label's spelling cannot establish that its classification is appropriate.

The legacy review-format vocabulary is retained exactly because the former
compatibility-format reference, now preserved in the private
`sgttomas/chirality` repository, cited it (formerly from the standalone SE
companion, consolidated here on 2026-11-04):

```text
FindingSeverity : CRITICAL | MAJOR | MINOR | OBSERVATION
```

These values classify review findings about deliverable content for consumers of
that format. They are distinct from historical governance-verifier severities
(`BLOCK`, `REVIEW`, `WARN`, `INFO`, `NOT_APPLICABLE`). Retaining that interface
does not reinstate the older review gates, and no enum value itself establishes
the technical severity of a finding.

### 7.8.4 State Machines Where They Fit

Product request, persistence and operation protocols benefit from explicit
state machines when their transitions and failure outcomes faithfully represent
the behaviour controlled. A deliverable's claims, dependencies and accepted
uses can vary independently. A state machine's scope follows the operation it
models; it does not supply a universal model of work.

## 7.9 Human Factors and Decision Authority

### 7.9.1 Responsibility Allocation

The person retains judgment and reserved commitments. Agent 0 maintains purpose
and continuity in the interaction; managers and executors are opportunities for
useful contributions. TASK's rule against delegating provides a particular
boundary once that role is selected. None of this requires the owner to
personally repeat every implementation decision or review every reversible edit.

An agent can help frame an ambiguous choice, but the framing is itself something
to examine. A choice reduced to two options is not necessarily easier to
judge well if it conceals relevant alternatives or assumptions.

### 7.9.2 Cognitive Load and Attention

A clear source, a concise return or explicitly stated uncertainty can reduce the
investigation needed, while repeated registers, notices and status mirrors can
increase it. Labels do not remove the need to examine how reliable a claim is,
and an immutable record can still be wrong or distracting.

Attention is a scarce part of professional work. Information should be
sufficient to review, use or recover the result, with detail accessible when
needed. The value of this arrangement must be assessed in actual use, including
by someone other than its author.

### 7.9.3 Proportionate Rigor

Rigor concerns whether an examination is adequate for its consequences, not the
number of forms or test runs. Numerical meaning warrants stronger evidence than
a reversible wording change. A routine change can come to matter when it alters
executable configuration or an embedded source.

Evaluating a control includes its cost: execution time, maintenance, attention,
false alarms and lost opportunities to do substantive work.
Removing a control is justified when its useful function is unnecessary or
adequately served elsewhere, not merely because it is inconvenient.

## 7.10 Cross-Cutting Patterns

### 7.10.1 Tree, Graph, Network and Attention

Composition, dependency and relevance are distinct views of the work. Attention
selects and relates them in a particular inquiry. A schema can support these
activities without exhaustively representing the world or a person's knowledge.
The graph can reveal opportunities for parallel work while leaving questions
about shared writes, resources and interpretation unresolved.

### 7.10.2 Local Meaning and Derived Views

Consumer-owned needs let an agent examine a relevant neighbourhood without a
census of global state. A generated answer avoids maintaining a second authored
graph, but it is only as fresh as the declarations it read. Stale or incomplete
declarations still yield stale or incomplete answers.

So the maintenance responsibility is to update current meaning when it changes
and to leave unchanged declarations alone. No storage arrangement removes that
responsibility.

### 7.10.3 Evidence and Its Limitations

Sources, checks and independent examination make grounds inspectable, but they
do not guarantee that every unsupported claim can be discovered or that a cited
source warrants the conclusion. Shared errors in models, fixtures and
expectations can survive several apparent layers of verification.

SWBPIPE makes this limitation concrete: a result can pass software validation
without becoming professional engineering approval. Similarly, recovery of an
App workflow cannot be inferred solely from a recovered conversation. Each claim
requires evidence about its own subject.

### 7.10.4 Complementary Controls

Controls are complementary when they address distinct failure modes or provide
independent evidence. Writing the same assumption into instructions, a schema
and a test may create repetition without independence. The assurance argument
must identify what each control checks and what remains outside it.

So the architecture supports a bounded argument about failures, not a blanket
claim that no single failure can compromise system integrity.

## 7.11 Assessment

### 7.11.1 What SE Contributes

The disciplines provide useful ways to ask whether boundaries are clear,
configurations identifiable, interfaces coherent, evidence appropriate, failures
recoverable and human attention well directed. They are resources for design and
criticism. Implementing a named artifact for each discipline does not establish
their value.

<a id="7112-a-revisable-relationship-to-the-four-pillars"></a>

### 7.11.2 A Revisable Relationship to the Four Perspectives

| Perspective | SE questions it motivates | What remains contingent |
|---|---|---|
| Ontology | Which objects, identities and relationships need to be distinguished? | Folder layout, schemas and storage topology |
| Epistemology | What supports a claim and how can its limits be examined? | Checks, source bindings and evidence formats |
| Praxeology | How do contributions become a usable result through action and correction? | Staffing, workflow stages and coordination mechanisms |
| Axiology | Whose purposes and responsibilities matter, and what costs are acceptable? | Decision interfaces and proportionate controls |

These questions constrain one another: a recovery failure can reveal a missing
distinction between outcomes, a new risk can change the examination needed, and
excessive procedure can consume the attention that sound judgment requires. The
framework holds together through such correction, not through permanent
commitment to one architecture.

Applicable obligations and constraints, uncertain premises, negotiable preferences
and control costs require distinct treatment. A missing physical input concerns
the grounds of the calculation. A mandated review concerns an applicable
obligation. A preference for a simpler interface and the attention cost of a
control concern available design choices. Agents can compare consequences and
alternatives; the person judges the arrangement in its situation. No universal
score or compulsory sequence resolves these questions.

### 7.11.3 Bounded Conclusion

Chapter 8 traces an inspectable arrangement in use: useful predecessor behavior
and governing distinctions become successor commitments and deliverables, then
working behavior in the redeveloped App. Findings change the product and its
production method. Human purpose, judgment and steering are foundational to
those observed results.

The evidence supports useful production and temporal continuity in this case.
Comparative safety, productivity and economical transfer to further settings
require their own comparisons. Systems engineering helps examine these claims;
it does not certify the quality of human judgment or settle the philosophical
capacities of all future machines.
