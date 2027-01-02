---
name: prd
description: Define what the Chirality Library should enable people and agents to understand, do and reconsider in their own undertakings.
metadata:
  kind: instruction
  surface: requirements
---
# Chirality Library — Product requirements

The Library keeps the Chirality Program's account of itself and the methods
people and agents use to develop it. Its purpose is to deepen understanding
of an undertaking **where the work is being done**, including what makes
the work worth doing.

The primary test is in another project. **What does an agent working
there come to understand through the Library?** What can the person working
with it now question, try, entrust to others or decide? A discovery there
can change what the Library teaches here.

In **Library v5.0.0**, each method has one [Agent Skill](#lib-15--use-and-adapt-a-complete-skill)
that a participant can use directly. Where work crosses sessions or
depends on contributions still to come, a team may also want executable
coordination. The [first workflow](#lib-17--follow-an-accepted-change-into-use)
is separate work. The v5.0.0 edition includes no executable T3 Code
workflow.

## 1. What did the check examine?

A developer is about to start work. The setup checker reports no missing
dependencies. The agent suggests going ahead.

In [an experiment with the Library's own checker](thesis/08_implementation.md#857-an-experiment-with-the-means-of-examination),
one run examined both links in a sequence of three deliverables. In another,
the last dependency was missing. A change of separator from `>` to `→` put the
sequence outside the notation the checker read. It examined **neither link**.
Both runs returned an empty list of findings.

The [revised checker](../tools/validation/README.md#setup-cross-checks-xsu)
warns about `→`. A developer who never reads the thesis can inspect the
declaration, correct it and find the missing dependency. But substituting
`⇒` in the same example at [the revision examined](https://github.com/sgttomas/chirality-library/blob/031716443c329e8a412071674da62bbc48703a5e/tools/validation/validate_setup_crosschecks.py)
produced no warning. The count of pairs examined was still zero.
The question **what did it examine?** travels further than the fix for
one arrow.

Suppose the team restores the missing dependency and checks both links.
**Can the work begin?** The answer still depends on what someone needs
to do. A preliminary range may let a team compare alternatives today.
Issuing the design may require a confirmed value. Recording that need
commits nobody to supply it.

An agent could propose splitting the work. A practitioner could turn the
distinction into a lesson. Another team could discover that every plan
calls on the same reviewer while the reviewer still has a choice about
taking the work. They could ask whose options would close if that person
agreed. These are possible developments of the example. The experiment
established what the checker examined.

The Library's surface is **understanding expressed in a form someone else
can work on**. Here the distinction between finding nothing and examining
nothing is itself a subject of work. A reader can find it in an argument,
encounter it in an instrument, challenge it with experience and give it
a form someone else can use.

## 2. What people and agents should be able to do

A holding is something the Library makes available for use or reference,
from an authored work to a command a project runs. Its obligations follow
what it offers and what people are invited to rely on. The examples
illustrate choices of form.
[Section 6](#6-how-to-examine-the-result) describes how to judge the result.
For references from existing scopes, see [the earlier basis and transition](#7-passage-to-the-successor).

**What is the same when the form changes?** A **method** is a reusable
way of working. A **skill** is a package of instructions and resources
an agent can draw on. A **workflow** in the T3 Code sense is a program
that coordinates work. A **tool** performs an operation.

One method can inform several examples, tools or steps in a workflow.
Keep its reusable instructions together in one skill. A skill can help
someone write a workflow or guide an agent in one of its steps.
A workflow can also run entirely in code. A run is one execution of
a particular definition.

People and agents take part in an undertaking for a purpose. A role
describes the capacity in which someone contributes. An assignment
entrusts particular work to a participant within granted authority.
The environment shapes what they can reach and do. What took effect,
what reached the recipient and what the recipient can responsibly do
with it each need their own evidence. Supplying a skill package alone
tells us little about the skill a participant develops.

In earlier editions **workflow** also meant a readable method.
The [v5 decision](#7-passage-to-the-successor) ends that use in selection.

### LIB-01 · Find a way into the work

A reader may arrive with an unfinished task, a surprising result, an
example they want to imitate or a question they cannot yet put into words.
Let them start from the [public entry](../README.md), the material itself
or a method offered in another application. A maintainer can start from
the [development entry](../AGENTS.md#chirality-library-development-entry)
and locate the applicable role, authority, instructions and affected work.
Opening the Library starts no assignment.

Support search in ordinary files, following sources and examples, selecting
an identified method and making bounded queries where structured material
exists. At the point of use, let a participant establish what they have,
where it came from, what else it needs and where its account stops.
Distinguish an instruction from an explanation, illustration, proposal or
historical source. Expose conflicting names, incomplete searches, inferred
connections and unknowns. A reader can pursue a different interpretation
without first classifying the whole undertaking.

### LIB-02 · Develop and challenge an understanding

Keep the [thesis](thesis/README.md), [Framework](thesis/CHIRALITY_FRAMEWORK.md)
and [Program architecture](SYSTEM_ARCHITECTURE.md) available as connected,
authored accounts. Someone examining a consequential proposition should be
able to identify its grounds, the conditions under which it was advanced,
its consequences in practice and what might give reason to revise it.
Distinguish a commitment, a conjecture and an observation. Preserve the
author's meaning and attribution when offering a rival account.

Let people and agents work from the same material and develop different
readings. Bring a difference back to a case in which the readings would
change what someone could justifiably do. Allow the inquiry to change the
question, the division of work, the explanation or the purpose. Where
the evidence runs out, a better question with a way of pursuing it can be
a useful result.

A participant may develop a distinction through prose, mathematics, an
example, a drawing, a method, software or another form suited to the work.
When changing form, show what survived and what the new expression leaves
out. A requirement for judgment can disappear when an example becomes an
automated check. A rule embedded in a tool may need to be recovered before
anyone can question it.

### LIB-03 · Use a result without its author

Let a practitioner or an agent take up a useful part directly. Provide
the instructions, inputs, dependencies and examples needed for its stated
use. For an executable operation, make its effects, failure behaviour,
limits and recovery intelligible to the caller. If it can proceed with
partial information, show what was examined, omitted or unavailable wherever
that difference could change reliance. Give a usable next step when a
required resource is absent.

For a person who encounters a Library result through another product, make
the distinction needed to interpret it available across that boundary.
For instance, a caller needs a way to distinguish zero findings from zero
comparisons. The product owner chooses how to present the result. Examine
what actually reaches the recipient before claiming that the distinction
survived the exchange.

### LIB-04 · Teach, adapt and return a discovery

Use the [books](alignment-manual/README.md), [courses](human-team-courses/README.md),
worked examples and methods to let someone practise a judgment, encounter
a case that defeats an apparently good rule and explain their next choice.
A person may work alone, learn with an agent or teach somebody else.
Understanding belongs to the knower. A saved explanation gives another
person an opportunity to develop their own.

Let a participant try a variation locally, keep the earlier version and
offer a correction, a counterexample or an entirely different use back
to the Library. The responsible maintainer must be able to reproduce or
examine the difficulty, compare alternatives and carry a warranted change
to its source. A contribution may be useful in one project and remain
local. Preserve the ability to decline publication, continued maintenance
or adoption. Reusing a method carries no prior assignment or grant.

### LIB-05 · Reconsider how the Library learns

<a id="34-coherence-and-verification--o2-o3-o4"></a>

When a finding calls the basis of the work into question, examine it with
the people who can change that basis. Carry forward the four perspectives
of [the earlier R11](https://github.com/sgttomas/chirality-library/blob/031716443c329e8a412071674da62bbc48703a5e/docs/PRD.md#34-coherence-and-verification--o2-o3-o4).
They can change one another in the course of one inquiry.

| Perspective | Question a participant can pursue |
| --- | --- |
| Ontology | Which things or relationships have we treated as one? What becomes visible if we separate them? |
| Epistemology | What supports this claim? What else could account for the same result? |
| Praxeology | What could we try now? Could changing the means of examination reveal a failure we have been missing? |
| Axiology | Whose options change, who bears the cost and what would make another undertaking more worthwhile? |

Apply the inquiry to the Library's own explanations, methods, checks and
criteria. A group can improve a result by correcting an application of a
sound method. It can also discover that the method makes the wrong thing
easy. Preserve the case that exposed the difference. Compare a proposed
revision with the earlier practice, including a case the earlier practice
handled well. Rejecting a revision can be a sound outcome. A claim of
improvement needs evidence from subsequent work.

## 3. What the Library supplies to the Program

### LIB-06 · Keep the contributions distinct and usable together

The Library holds the Program's account of how its parts relate. Revise
that account when the work gives reason to redraw a boundary. Check
claims about another component against what its owner has undertaken
or what can be observed at an identified revision. Label possible
compositions as possibilities.

The [Program architecture](SYSTEM_ARCHITECTURE.md) carries the thesis
and Framework into practice through people's ability to organise and
direct a distributed team of agents. **Chirality App, Chirality Project
and SWBPIPE** are in persistent development. Each extends what people
can do directly and with that team.

| Application and purpose | What the Library can contribute | What the application owner determines |
| --- | --- | --- |
| [App](https://github.com/sgttomas/chirality-app/blob/f0e2a5cc80d5d4d7e08bc7f322cec9c4f76fb021/docs/PRD.md#2-what-the-person-can-develop) · Develop instruments, applications and the working environment itself in a general-purpose workspace | Roles, skills, examples and optional workflow definitions | What the workspace offers and bundles, and how people can change the tools and methods their agents use |
| [Chirality Project](SYSTEM_ARCHITECTURE.md#the-surfaces-of-the-program) · Help a team decide whether it can deliver the scope with the people, money and time available, then follow its commitments from proposal through award, change and completion | Methods to relate the design basis, scope, deliverables and needs to the work being estimated and scheduled. A team can choose a default breakdown as a starting point for a new job. Existing jobs keep their own. | How the application supports the organisation's practice, accommodates the structure the team develops and traces changes into estimates, schedules and forecasts |
| [SWBPIPE](https://github.com/sgttomas/SWBPIPE/blob/b826901757552b0d1c341e54dc76524ab0475822/docs/PRD.md#1-purpose) · Design piping systems and examine their behaviour | Methods and examples for tracing a result to the model, assumptions and checks behind it | How the application models piping, calculates stresses, displacements and support loads, and presents results for examination |

**Composition.** The [Program architecture](SYSTEM_ARCHITECTURE.md)
asks how people and agents can discover what they need from the work
at hand, within a project and across the Program. A question can bring
independently useful contributions together for the first time. For
example, a planner could compare a piping study with a schedule. Can a
colleague identify the restraint the study relies on, check its match
to the planned work and tell whether a change calls for repeating the
study? The team making the connection decides what it means, who will
maintain it and what another participant should find at the point of use.

**Root** examines how the Program works and learns across projects.
Experience anywhere in the Program can inform a change in any part of it.
The Library can supply an identifiable method, the claim under examination
and a way to try a counterexample. Root determines how to investigate
the consequences with the evidence it may use.

**Across domains**, the Library contributes reusable methods,
[Engineering Tools](SYSTEM_ARCHITECTURE.md#what-the-team-can-draw-on-across-domains)
provides open-source offline software for reference libraries, evidence
and recorded-decision checks, dataset preparation, model comparison and
operator interaction rehearsals, Reference Library develops source
collections and research tools, and Models R&D develops and evaluates
specialised models. [Dispatch](SYSTEM_ARCHITECTURE.md#where-dispatch-fits)
is designed to bring a team's own local models into distributed work. T3 Code
and Pi are chosen external dependencies for that arrangement. Fleet
independently manages the computing environment supporting development.
This account grants no access to private holdings and adds no software
or service requirement to Library methods.

Each application owner chooses its dependencies. Independent development
of [Engine and Scale](https://github.com/sgttomas/chirality-library/blob/7058d8c15baec2928264b7365772a31e3dd2c709/docs/SYSTEM_ARCHITECTURE.md#how-the-architecture-changed)
has ended. No maintenance obligation transfers.

The Library can also offer practitioners methods for examining an
exchange and distinguishing a dependency, an offer, a commitment and
the consequences for others. Someone may use an ordinary worksheet
to show a relationship the Library's methods missed. The Library can
make the resulting question available to the next team without taking
custody of the worksheet or assuming control of that work.

<a id="23-boundaries"></a>

**Boundaries.** Each application defines its operations and what its
results mean. Practitioners judge whether a result is adequate for their
use. Each project retains its own authority, access decisions, data,
operating rules, product acceptance and release. People remain
answerable for commitments they undertake and for the professional
judgments assigned to them. Agents can initiate inquiries, propose
alternatives and act within delegated authority. A role, a saved method
or a shared name confers no permission. Keep App v3 and Runtime frozen.
Recovery of their historical sources does not reactivate development.

The Library excludes standing global audits, a central relationship graph,
a subscriber registry, automated project management and any compulsory
companion. A project can develop its own arrangements for using the
Library. It chooses which programs to deploy, where they run and what
they may do. For example, [a workflow can await an examination](#lib-17--follow-an-accepted-change-into-use).
The project decides who undertakes the work and what happens next.
The Library supplies no standing service to direct projects.

### LIB-07 · Support work from intent through change

Provide the shared [roles](../agents/registry.json), working methods and
tools through which an undertaking can be understood, divided, exercised,
examined and changed. Let a small contribution begin with a sufficient
brief. Let a larger project follow a decision from its intent through
the work and the product to the use it was intended to serve.

Offer these 21 [Agent Skills](#lib-15--use-and-adapt-a-complete-skill)
independently. The [4.1.0 index](https://github.com/sgttomas/chirality-library/blob/3d7f6794cc0c180bff71706fe55ca86e71c3edaa/workflows/index.json)
identifies the comparison set for V8. Only the authoring method changes
name, from `create-workflow` to `create-skill`. This selection sets no
quota for later additions.

| What the practitioner needs to do | Skills in v5.0.0 |
| --- | --- |
| Make a useful way of working available again | `create-skill` |
| Develop a working design basis memorandum from sources | `prepare-sources-and-dbm` |
| Design a data application, establish its domain basis, bind its calculations and build it | `data-app-spec`, `domain-knowledge-intake`, `analysis-binding`, `data-app-build` |
| Form software intent or recover a basis for a successor | `software-prd`, `reverse-engineer-software` |
| Divide an undertaking and examine the proposed structure | `project-decomp`, `software-decomp` |
| Define contributions, state what they need and decide what can proceed | `define-work`, `dependency-extract`, `construct-local-work-graph` |
| Establish the working environment, author scopes, amend them and examine the effects | `project-setup`, `scope-of-work`, `scope-change`, `audit-scope-closure` |
| Compare a change or a whole undertaking with its commitments, reconsider the practice and examine local adaptations | `bounded-reconciliation`, `reconciliation`, `reflect-on-work`, `compare-library-derivations` |

Use [create-skill](../skills/create-skill/SKILL.md) to develop a reusable
method from a conversation. Teach the author how to prepare and
examine a skill and how to decide whether any coordination deserves
its own program. Use [create-workflow](../skills/create-workflow/SKILL.md)
to design or write a T3 Code Workflow. This distinct skill shares a
name with the earlier authoring method in 4.1.0. Make the intended form
explicit before saving or offering either. A request to retain a method
authorizes no deployment.

**Data applications.** Make this family available as a standard offering
for App and for independent use. A person should be able to turn a question
about their data into an instrument, examine how the displayed result was
obtained and change the design through use. Keep the design vocabulary,
schemas, patterns, examples, checkers and means of binding calculations with
the methods. Distinguish a design that addresses every stated need, a
specification that can be built, a build that conforms, a method appropriate
to the data and a result adequate for the decision. App decides how these
methods appear in its product.

For example, extend the [illustrative groundwater review](../skills/data-app-spec/examples/gw-review.design.yaml).
Two wells show no recorded exceedances. For one, every scheduled sample
was tested and fell below the limit. For the other, the lab returned no
results. What would a person preparing next year's sampling plan need
to see? Let them try the distinction in a view, follow it back to the
source observations and challenge the recommendation it informs. The
practitioner remains responsible for deciding the plan.

**Decomposition.** Derive the common method from `software-decomp`.
Keep both entry points. Both should connect purpose, scope, responsible
contributions, needed inputs and the means of examining the result. Preserve
the project method's treatment of disciplines, kinds of work product and
individual artifacts. Preserve the software method's separate accounts
of work and product, the allocation between them, interfaces, order of
work, module depth and examination of the integrated result. A team can
undertake a study and develop the instrument it uses without conflating
their acceptance decisions.

**Reconciliation.** Modernize the whole-undertaking method for current
projects. Look in both directions. Which commitments lack a result or
evidence? Which capabilities, including ones outside the latest change,
lack an accountable home? Check proposed ownership with those concerned.
Distinguish a person who declined from one who was never asked. Separate
a missing implementation from stale wording and from a decision made
but never applied. Check the actual repairs against the authority given.
Keep ordinary reconciliation within the change doing the work.

### LIB-08 · Reduce the offering without losing the work

The [earlier reduction](https://github.com/sgttomas/chirality-library/blob/1e8b95aad5aaf43091f57c929156c3675041289b/docs/PRD.md#lib-08--reduce-the-offering-without-losing-the-work)
governs the holdings withdrawn or preserved at that time. Its five
retired skills are distinct from the new expressions of the 21 retained
methods. Check those exclusions against the evidence of that reduction.

Preserve `semantic-matrix-build`, `lens-register` and `semantic-lensing`
with their [semantic algebra](https://github.com/sgttomas/chirality-library/blob/031716443c329e8a412071674da62bbc48703a5e/workflows/semantic-matrix-build/WORKFLOW.md#semantic-algebra),
examples and supporting tools for future inquiry. Keep them outside ordinary
setup and distinguish them from the active offering. Keep the earlier
`project-setup-retained` instructions recoverable at their historical
edition. The matrix builder requires `_CONTEXT.md`, absent from current setup.
Preservation makes no claim that the sequence runs on a current project.
Whether a short phrase at a particular matrix, row and column helps someone
see their work differently, and how best to construct the matrices, remain
open.

Keep the other 46 workflow packages from the
[reviewed index](https://github.com/sgttomas/chirality-library/blob/031716443c329e8a412071674da62bbc48703a5e/workflows/index.json)
and the five retired skills outside active use. Check actual uses before
removing dedicated tooling. Keep the useful preparation guidance in `project-setup`,
including the distinction between no needs declared and no inputs required.
Keep read-only orientation to unfamiliar software in the development
environment guidance. Keep the judgment about what a dependency query can
establish with the methods and tools that use it. Keep the old lifecycle
procedures out of `scope-change` and `audit-scope-closure`. Keep the
distinction between accepting a change, implementing it and following its
consequences into use. A retired identity must fail as unknown in the new
edition. Never silently redirect it to another method.

Retain shared capabilities wherever they are still needed, including role
and method discovery, queries, test selection, validation, rendering,
publication and recovery. Examine use at the level of the operation. A
manual rendering test can live beside retired publishing tools. Preserve
the evidence of earlier human examination, including reviewed equations,
under its holder's control. Retain support for validating, indexing and
selecting local skills and any future additions. Earlier editions keep
their original identities and contents.

Continue to refuse creation of legacy phase folders, control files and
DOMAIN workspaces. Keep the explicit `--current` setup route.
Report that legacy creation is unsupported and leave the destination
untouched.
Current preparation must preserve existing work, including empty files,
on first use and on repetition. Refuse conflicting identities without writing.

Keep the existing readers and checks for historical project layouts and
four-document kits. Recognize older project inputs and reject incomplete,
ambiguous or unauthorized mixed inputs.
Opening or checking a project must never convert or overwrite it. Conversion
requires its own authorization. Ending legacy creation leaves those
obligations in force.

<a id="36-work-and-repository-change-evaluation--o2-o3-o4-o5"></a>

The [earlier R18 amendment](https://github.com/sgttomas/chirality-library/blob/031716443c329e8a412071674da62bbc48703a5e/docs/PRD.md#36-work-and-repository-change-evaluation--o2-o3-o4-o5)
ended the Library's obligation to supply a repository-change evaluator.
Its original evidence and qualifications remain historical. Keep
`evaluation-protocol`, `evaluation-report` and the associated project
evaluation tools retired. Independent examination remains with the project.
There is no common review report or reader to establish as a condition of
participation.

## 4. What a recipient can rely on

### LIB-09 · Use the Library independently

A person can read, copy or use selected material from ordinary files, a
Git revision, a published archive or a documented interface. Include the
resources, notices, licences, dependencies and limitations needed for that
use. Reading requires no Git installation. State actual prerequisites for
operations that need more, including a resolvable Git revision for project
queries. Ordinary use must work without private inputs, credentials, a
sibling checkout, a mandatory application or an online service.

Maintain the catalog, index, role definitions and method resolution used
by consumers. Regenerate and check derived indexes from their owning
sources. Use an index to find a method and read the selected source to
establish what it says. Distinguish the selection, any local adaptation
and the edition an application bundles. Preserve the identity of the
source actually used even when names collide. A project can try, decline or
adopt a change independently. Let it compare a local adaptation with both
its earlier source and the proposed replacement where available.

### LIB-10 · Change and publish dependably

Before retiring or moving a holding, identify the affected uses,
authority and replacement or historical standing. Account for callers
outside the changed files. Keep accepted records and earlier editions
at their own revisions. Preserve original identifiers and verify recovery
for moves and retirements outside the [v5.0.0 method change](#7-passage-to-the-successor).

Whenever a change affects an interface a named consumer uses or the
material it reads, exercise that consumer's maintained reader or fixtures
at an identified revision against the exact Library candidate. State what
worked, what broke and what remains unverified, even without a release
compatibility claim. For the v5.0.0 method change, report the consequences
for earlier readers. Their incompatibility does not hold integration or
publication. Each consumer decides whether and how to adapt. This is
a one-release exception. For all other changes and every later release,
including later 5.x releases, hold an incompatible change until a
supported path or coordinated adapter exists. Continue unaffected work.

The owner publishes named editions from verified revisions. Build the
complete source archive from committed Git objects. Preserve file contents
and modes, supply a verifiable checksum and required notices, and check
rendered reading editions against their identified Markdown sources.
Give a change account against the preceding basis. Explain
the difference in meaning or use, reason, dependencies, migration and known
limits. Keep [inspection of releases and changes](../README.md#inspect-changes-before-adopting-them)
available through ordinary polling and comparison. Report a failed or
partial comparison as such. Publication is separate from integration,
and each consumer chooses its edition. A named release is the default.
A project may explicitly select a development revision.

### LIB-11 · Preserve authorship, privacy and authority

Keep responsibility for the thesis and other authored works with their
authors and authorized custodians. A reader may contest an account or
offer a revision. Changing the maintained work requires the corresponding
authority. Preserve original editions, attribution and the standing of
claims when publishing or adapting material.

Keep private evidence, project data and credentials outside the public
Library. Where a case cannot travel, use cleared material or a constructed
example and state its limits. A participant can withhold a contribution.
A gap in access limits what the recipient can claim. Library use grants
no access to a project's work and creates no duty to disclose it. Keep
the required credential and publication checks in force.
Repository rules, release decisions and operating permissions stay with
their owners.

## 5. How the Library develops its own practice

### LIB-12 · Use the methods on the Library itself

Use the Library's own methods for decomposition, setup, scope, dependencies,
review and change. Give each accepted contribution a local purpose related
to the whole and a way to examine its adequacy. Maintain the scope and
consumer's needs in `ScopeOfWork.md` and `deliverable.yaml` beside one
another under `execution/PKG-nn/DEL-nn-nn/`. Keep the work, tests and
publications in their source locations and the pointers accurate.

State what each input must support, for which use and when. Preserve
separate uses of the same input, reciprocal needs, technical holds and
unresolved sources. A need creates no supplier commitment or automatic
order of work. Neither a declared relationship nor a passing structural
check establishes suitability. Examine the actual input against the
condition for this use. Derive relationships on demand and decide what
can proceed and what must wait. Reconsider the route as evidence changes.
Keep one owner responsible for integrating the contributions. A project
can use this approach without maintaining a global graph or progress register.

Establish the working environment early. Where recurring errors can be
prevented by design or caught by an executable check, make the tools and
checks carry that work. Ask what wrong result could pass. Keep judgments
that require people visible. Add dedicated tooling where an actual use
shows a gap. Keep instructions consistent with the available commands
and their failure modes.

### LIB-13 · Revise a holding and the means of revising it

Let a maintainer receive a contribution, identify what governs it, diagnose
a discrepancy and follow the proposed change into affected instructions,
explanations, publications, tools and uses. Reconcile them in the change
or identify the earlier basis that a preserved account describes. Bring
changes of purpose, commitment, acceptance criteria, risk or holds to
the person who can decide. Keep independent work moving.

Use the preceding instructions to examine their own replacement. For the
v5.0.0 method change use the identified prior revision for that examination.
Otherwise keep those instructions usable and recoverable through adoption.
Exercise the actual candidate in proportion to the consequences. Require
independent scrutiny and focused regression checks where changes affect
numerical meaning, persistence, destructive operations, authority, access,
public disclosure, publication or consumer interfaces. Keep the evidence
for meaning, executable behaviour and compatibility distinct. Preserve
the [standing review and verification rules](../AGENTS.md#verification-and-authority).

After interruption, another authorized maintainer can recover the basis,
usable result, checks, outstanding decisions and next action from the
work and review. Establish the effect of an uncertain operation before
repeating it. Where exclusive custody matters, identify the holder, item,
operation, actual enforcement and release or recovery condition. Keep the
last integrated material available. A past record creates no assignment
to resume the work. Elapsed time gives no authority to discard it.

### LIB-14 · Find and develop a method

A planner asks how to compare two schedules. An agent notices that
identical totals cover different work. Let either find a way to question
the comparison. Support discovery both by **the question someone brings**
and by **the situation they encounter**.

Let people find and relate methods by the following distinctions. Use
plain descriptions where they suffice. One method can have several
uses. A discovery can enter the Library before it fits a category.

| What someone wants to know | Useful ways to look |
| --- | --- |
| What am I trying to do? | Establish a basis, define contributions, organize the undertaking, build and connect, examine a result, revise or retain a practice |
| What might change? | The work, an instrument, a relationship, a method, the working environment or the way someone understands the question |
| What would equip the agent? | A reference, a technique for a particular situation, a procedure for producing a result or a method for directing several contributions |
| What would I entrust to a workflow? | A calculation, the order or separation of contributions, a wait for a decision, a resource limit or recovery after interruption |

Make five things easy to find in the material offered.

1. When might I use it?
2. What could I have in hand afterwards?
3. Who takes part, what can a particular host enforce and what choices
   remain with each participant?
4. What experience supports it and what is still proposed?
5. Where can I find other expressions of the same method, if any?

When a method changes, follow those relationships in both directions.
For example, a team may revise the questions a review skill asks while
its workflow still dispatches the earlier brief. Let the maintainer
locate the difference, decide whether it matters and examine the
correction. A different implementation may preserve the same practice.

Let the [Framework's four perspectives](thesis/CHIRALITY_FRAMEWORK.md#32-the-four-perspectives)
correct one another as in [LIB-05](#lib-05--reconsider-how-the-library-learns).
In the schedule example, a skill can help the agent notice that only
one total includes procurement. A workflow can wait for the planners
to explain what each included. Their answers may change the subject
of the comparison or show why waiting would cost more than the decision
warrants. Give the reader a case that can expose such a difference.

### LIB-15 · Use and adapt a complete skill

Use the [Agent Skills specification][agent-skills] and identify the
revision examined for each edition. Maintain one `skills/<name>/SKILL.md`
per method. Use string keys and values in skill metadata. Let a participant
discover a skill by name and description, read that file when selected and
obtain the supporting material needed for the work at hand. Include the
necessary resources and identify how to obtain and check external
prerequisites, including shared tools. Identify a missing part and the
use it prevents.

**Identify the selection.** Accept `Skill: <name>` or a qualified skill
identity. Make the origin, root, name, selected files and revision or
content identity clear. A path in an earlier conversation alone cannot
establish what the agent received. Reject earlier forms and retired
names without substitution or execution.

A person can inspect a package, try an adaptation privately, decline it
or retain a distinct local version for a fresh session. Keep drafts
outside discovery. Before registration, let the person examine the
complete package and choose whether and where to make it available.
Identify which clients could discover it. Preserve the source and
distinguish a variation even if the names match. An agent recognizing
a skill from its description acquires no assignment or permission to act.

**Preserve the limits.** Each package must state the eligible roles in
`execution.json`. Check the instructions, resources, command bindings,
tool limits and role restrictions. Verify bundled skills against a trusted
reference outside the editable package. Identify independently supplied
skills by their own project or user catalog. Use the same checks for
indexing and direct selection. Withhold a selection if a required file
or restriction is missing or unverifiable. Never infer a grant from an
omission.

Make the limits intelligible even where the host cannot read a
companion file. Never translate a restriction into the specification's
experimental `allowed-tools` pre-approval. Show what the Library resolved,
what the host supplied and what it enforced to the extent each can be
established. Leave the rest unconfirmed.

For a local adaptation, let the adopting project compare the earlier
source, its own variation and a proposed replacement. Supply a tool for
repeatable comparisons of skill content, dependencies and effective
restrictions. Use the skill to examine what differences mean and what
to keep. Report missing or ambiguous correspondences. Without the earlier
source, limit the comparison to what is available. A candidate comparison
alone cannot advance a project's recorded adoption. Check the actual
published source before recording reconciliation with a named edition.
The adopting project owns that record.

### LIB-16 · Choose executable coordination

Supply separately selectable definitions for [T3 Code workflows][t3-workflows].
The Library maintains the shared source. The adopting project controls
deployment. Ordinary use of a skill remains possible without the workflow
runtime. [App's requirements][app-transition] describe its own selection
and execution responsibilities. T3 Code 0.1.17 is the reference for this
design. Its Workflows feature is in Labs. The Library is independent
and unofficial. [T3 Tools, Inc.][t3-policy] has no affiliation with
the Library and does not endorse or maintain it. Support claims require
evidence for the actual host and version (Q6).

**Inspection must be safe.** Keep received definitions and drafts outside
watched directories and loaders until evaluation is authorized. Even
[checking a definition on save][t3-load] can evaluate code. Obtaining an
edition, viewing its contents, saving a skill or making it discoverable
must never install, enable or run a workflow. Before evaluation identify
the definition and its dependencies, the server, permitted triggers,
data, actors and possible effects. Make it possible to check what would
be enabled and to decline it. A disconnected server supplies no
authority to choose a different one.

**Know what will continue.** Identify the definition and version behind
a run, its inputs and the particular skill and tool revisions used where
known. Distinguish waiting for a choice, a failure, a refusal, cancellation
and completion. Account for work already passed to others. Keep the
dependencies needed by unfinished runs available, or stop and expose
the limit before relying on a replacement.

A stored result describes what a step observed then. When a decision
needs current evidence, make a fresh observation and distinguish it from
[a replay][t3-replay]. Recheck relevant authority before further effects.
If an external change may have taken effect, establish the outcome or
use a demonstrated protection against duplication before retrying.
Preserve an unknown outcome where neither is possible. A refusal on the
merits goes back to the responsible person without an automatic retry.

Treat inputs, questions, replies and stored step results as disclosures
to the systems and participants that can receive them. Establish what
may be retained, where and by whom. Use permitted references in place of
private contents where possible. Decline a route that cannot respect the
limits. A run history conveys no engineering approval.

### LIB-17 · Follow an accepted change into use

The first executable workflow follows an accepted scope amendment
through implementation and independent examination. It coordinates
parts of [`scope-change`](../skills/scope-change/SKILL.md) and
[`audit-scope-closure`](../skills/audit-scope-closure/SKILL.md).
A new skill package may validate even while an unchanged caller still
selects its predecessor. **Which uses have we actually examined?**

Establish the predecessor, the decisions and exact revisions they
cover, the accepted actions and the affected uses. Missing or
contradictory authority leaves the affected action unresolved. Keep
the project's own sources authoritative. Present the consequences still
to examine, route authorized requests and wait for returns as needed.
On return, read the relevant current work again. Expose changed
conditions and superseding decisions. Stop following a superseded
basis where it no longer applies.

The first workflow is read-only with respect to the project under
examination. It may coordinate examinations and record its own run.
Implementation, repair and decisions remain with their owners. Route
the examination to someone who neither authored nor applied the amendment.
Give that examiner the basis to trace each consequence beyond the changed
files and challenge an incomplete list of uses. If independence or access
cannot be established, identify what remains unexamined.

For each action, return what was accepted, what changed, what reached
each recipient and what remains open, with grounds and limits. A run
can finish with an incomplete examination. Withhold closure while a
required consequence remains unverified. The project's existing review
and decision route governs closure. Use no parallel register of project
status. Keep the same inquiry practicable without the workflow runtime.

### LIB-18 · Develop skills from practice

Develop and examine the following candidates with the people who would
use them. Each begins with a situation and a possible contribution.
These are working titles. A trial may warrant a separate skill, a
resource for an existing method, a revision or no addition.

| Candidate | What a practitioner and agent could try |
| --- | --- |
| Engineer the environment | Start with a correction someone had to make. Vary what the next agent encounters and see where the intervention helps or gets in the way. |
| Discover what you decided for me | Find a consequential choice that an implementation settled silently. Try another reading consistent with the request and expose where the results diverge. |
| Engineer away the uncertainty | Vary the arrangement so a disputed fact ceases to matter for this use. Identify the new obligations and when the uncertainty would matter again. |
| Develop my thinking | Give someone a way to vary a premise while they are still discovering what to ask. The inquiry may end with the instrument discarded. |
| Develop an instrument | Turn a worked example into a usable calculation, view or operation that another person can vary without the original conversation. |
| Question the comparison | Trace the subjects, dates, populations and units behind two figures. Try a case in which the same figures would justify different decisions. |

Begin by examining the applicable practice and what the Library already
offers. Keep the practitioner's authority over the conditions to vary.
Preserve authorship and local exceptions. For the first candidate,
start with [App's example][app-environment]. App decides whether to
offer its work. Examine any contribution on the same terms as other
proposed holdings. A useful local instruction can remain local.

## 6. How to examine the result

### Verification against the requirements

Exercise the following cases on identified material. Reuse relevant
evidence where its basis and limits still hold. These are acceptance
scenarios for the product. They add no standing report or per-change
suite. A proposed experiment, a walkthrough and an observed result
support different conclusions.

**V1 · Enter and use** (LIB-01, LIB-03, LIB-09)

Give a new participant a task and an extracted edition without Git.
Can they find the relevant material, distinguish guidance from examples
and earlier decisions, identify its source and use it with the stated
dependencies? Withhold one resource and check that the limit is apparent.
Under the Library's discovery rules, introduce a same-name local method,
then make it malformed. Show both origins when valid. The malformed
higher-priority entry must block unqualified selection without silently
falling back to the bundled method.

**V2 · Challenge a result** (LIB-02 to LIB-05)

Pass the opening example through a caller that shows a result to a user.
Try a complete order, a missing need and an unread order, including a
notation the checker fails to recognize. A person looking at the result
can tell which comparisons ran. A success indicator that conceals zero
coverage fails this case.

Let the recipient keep the original and try a local variation. Offer a
counterexample back, keeping any private material local. Have a maintainer
reproduce the difficulty and compare the two approaches on the failure,
an order that worked and prose that states no order. The recipient can
decline publication or adoption. Follow a warranted correction into the
tool and a teaching example. Can a new reader recognize the limit elsewhere?

**V3 · Build from a question** (LIB-02, LIB-03, LIB-06, LIB-07)

Use a new question and invented or public data. Distinguish a valid but
incomplete specification from a buildable one. Before building, have a
contributor independent of the builder derive the conformance suite from
the accepted specification and its identified resources. Examine and freeze
the suite. Check bound calculations against independently established
answers. Exercise the application against the suite.

From the displayed result, the practitioner can find the sources, coverage
and assumptions behind it. In the well example they can distinguish
tested below the limit from no results returned. Vary a condition so a
correct calculation ceases to answer the question. Have the practitioner
challenge the assumption, revise the design and specification and exercise
the revised build against independently updated tests. Check what another
user can now tell from the result.

**V4 · Change the Library** (LIB-05, LIB-07, LIB-12, LIB-13)

Take an actual change from objective to integrated result. Exercise both
decomposition entry points on suitable material. Show what they share
and what each preserves. In the project case, distinguish a discipline's
responsibility, a kind of output and its instances. In software, trace
work and behaviour separately to modules, check interfaces, order and
depth, and exercise a path through the product.

Try two uses of one input, reciprocal needs, an unresolved source and
a technical hold. Show why one activity can proceed while another must
wait. A structurally valid declaration alone cannot settle either choice.
Include a conflict across contributions and a capability missing from all
scopes. Check with proposed owners. Distinguish refusal, no answer and
never having been asked. Separate stale text, missing behaviour and a
decision still to be applied. Check each repair against its authority.

Revise a maintenance method under its predecessor. For a change intended
to affect agent behaviour, give a fresh agent a representative task
without the author's conclusions. Compare against earlier practice on
both the contested case and one that worked. Check what the change enables
the recipient to do and what it may have broken.

**V5 · Reduce and recover** (LIB-06 to LIB-11, LIB-13)

Check the exclusions from the earlier reduction against LIB-08.
A retired name fails as unknown without redirection. The three preserved
lenses and their resources remain findable for inquiry, outside active
discovery. A retained method that previously called a retired one must
work without a broken reference. Check its shared tools. Index and
resolve a supplied skill in a standalone project or user catalog, then
alongside the bundled skills. Reject earlier package formats.

Try legacy creation in empty and occupied destinations. Refusal must leave
the entire tree unchanged, including directories. Run current preparation
twice. Compare paths and bytes after each run. Existing empty and populated
files must survive both. A conflicting identity must cause refusal without
writes. Check a valid older kit with the historical format reader. Try
incomplete, ambiguous and unauthorized mixed kits. Check that they are
rejected and no inspection changes the inputs.

Interrupt a change. Have another authorized maintainer recover the usable
result and outstanding decisions, including custody where applicable.
Historical recovery grants no permission to restart frozen work.

**V6 · Offer and adopt** (LIB-06, LIB-09 to LIB-11)

Prepare and extract a release candidate. Compare bytes, modes, notices,
checksum and rendered editions with their committed sources. Inspect a
change from a prior edition, then limit the comparison and make it fail.
The reader can distinguish partial coverage, failure and no change.
Leave one consumer on its earlier choice. Let another use the change
account to preserve a deliberate local adaptation.

Identify the affected interfaces and named consumers independently of
any release claims. Exercise each affected reader or maintained fixture
as LIB-10 requires. For v5.0.0 show what an incompatible reader cannot use
and distinguish that result from refusal at an edition pin. For changes
outside this transition demonstrate the hold or supported route on an
incompatible change. Report an unavailable examination as unverified for
owner disposition. A missing comparison supplies no compatibility result.

**V7 · Attribute a claim** (LIB-02, LIB-06, LIB-11)

Choose a passage about another component. Compare its promise with its
owner's requirements and what can be observed at the cited revision. Offer
a different interpretation. A reader can identify the original author,
the grounds for each account and who can change the maintained text. Check
attribution, standing and disclosure in the public version. A proposal
leaves the original intact.

**V8 · Carry a method across** (LIB-01, LIB-07 to LIB-11, LIB-14, LIB-15)

Compare the 21 skills in LIB-07 with the identified 4.1.0 controls.
Use a case each method handled well. Check the name, description,
instructions, resources, links, tool prerequisites, roles and effective
restrictions. Account for changes of origin, root, kind and path. Examine
any change in what a participant has to decide. Identify missing uses,
duplicates and unexplained substitutions even if the count is correct.
An omitted safeguard or missing required resource fails the affected use.

In a clean extraction, try `Skill: scope-change` and the retired
`Skill: project-setup-retained`, both bare and source-qualified. The
first selects the intended instructions for an eligible role. The second
fails as unknown. Select `create-skill` and `create-workflow` by both
forms and verify the distinct authoring instructions. Reject the earlier
`Workflow` fields, `--workflow` and identities of kind `workflow`, even
alongside a valid skill. No selection may start a program. Repeat the
inactivity check with Workflows enabled only on a separately authorized
T3 Code test host under Q6. Report host effects as unverified without
that trial.

Select a project variation alongside a bundled copy of the same name.
Change a supporting file while leaving the entry text alone. Remove
`execution.json` from `project-setup` and from a skill whose control
relied on defaults. Neither may resolve. Try `scope-of-work` with an
unavailable shared tool and an unbound command target. Test with and
without the index. Reject an unsafe or incomplete use and explain why.

Use the comparison tool on a deliberate local difference, a missing
baseline and a selection that compared nothing. Distinguish each from
a complete comparison with no differences. Decline an adaptation and
check that the user's selection is unchanged. Follow one changed copy
into a fresh agent session. Which source was selected, which content
reached the agent where observable and which effects were possible?
A host discovery list alone cannot answer these questions.

Check the [current App catalog reader][app-catalog] on its pinned edition
as a control. It verifies the full export before adapting its methods.
The [earlier App test][app-reader] illustrates a distinct assumption
about the agreement between indexed names and package directories.
Examine the actual v5 candidate separately with each affected consumer's
maintained reader or fixtures under LIB-10. A refusal at the edition pin
alone cannot establish what a reader understands.

**V9 · Follow a change across a wait** (LIB-10 to LIB-13, LIB-15 to LIB-17)

Exercise the workflow on an actual accepted amendment, using the
Library's own transition when available. Have someone independent of
the implementation compare it with the same inquiry conducted from
the instructions and project sources alone. Keep that independent route
available. The candidate cannot supply the sole grounds for accepting its
own change.

Inspect the definition without evaluating it. Obtain the edition and
make the skill discoverable. Check that neither action registered a
workflow or enabled a trigger. Try using the skill with Workflows
disabled. In a separately authorized test environment, exercise the
actual workflow. Identify the server, version, triggers and effects
permitted. Pause while waiting for a contribution. Replace an input at
the same path and introduce a later definition. Resume the earlier run.
Can the examiner distinguish the stored result from a fresh reading,
identify the change and find an unexamined use outside the diff?

Try conflicting decisions, a missing reply and supersession. Try
assigning the examination to the author and then to someone who applied
the change. Neither can supply the independent examination. Disconnect
the selected server and check that work does not move to another.
Distinguish cancellation from refusal and failure.

Interrupt a run after an external effect but before confirmation. Use
safe substitutes for consequential external actions. Look for duplicate
work, lost holds, sensitive data retained beyond the permitted boundary
and a claim of closure that the evidence cannot support. Compare what
both routes found, missed, cost and left for the next participant. A
tie or an inconclusive comparison leaves the claimed benefit open.

**V10 · Develop and question a skill** (LIB-02 to LIB-05, LIB-13 to LIB-18)

Take a real difficulty through a draft, a private variation, an exercise
and the decision to keep, revise or decline it. For each candidate in
LIB-18, identify the case, what existing guidance already covers and
the grounds for its disposition. Try searching both by purpose and by a
situation encountered mid-task. Try an unfamiliar use outside the
original categories. Compare conduct as in V4 before claiming that a
skill changes what an agent does.

Change one method expressed in both forms. Can another maintainer find
the affected steps, judgments and expectations, expose a version that
still applies the old rule, and keep an unrelated use working? Check
what the recipient can now do without the author's conversation.

For product acceptance, show that the selected uses work together, that
the requirements have been examined and that each material gap has been
resolved or brought to the owner for an explicit decision. Include the
results and limits of validation in another undertaking. The owner judges
whether the benefit warrants the cost.
An unavailable check remains unverified. A release, a consumer's adoption
and a claim of benefit each need their own grounds.

### Validation in someone else's work

**Give the next team a problem the authors did not choose.** Invite a
practitioner elsewhere in the Program and an agent unfamiliar with the
original discussion to bring an undertaking of their own. Start with the
work as they received it. What were they about to do, on what grounds,
and what could still change? Let them use the Library without coaching
from the author. Include someone who encounters just the resulting
instrument or advice.

Look for an observable difference. A participant might identify two uses
of the same result, decline an unwarranted commitment, discover an
alternative while there is time to pursue it, or decide the work is worth
doing for a different reason. Ask what in the Library contributed, what
else could explain the difference and who could challenge it. Record a
failure to help as readily as an apparent gain.

Compare with ordinary resources, equally capable agents, equivalent
authority and the same freedom to make tools. Use fresh comparable work
and vary the order where practical. Repeating a known answer can show
effort or reproducibility. It cannot establish independent discovery.
Consider displaced effort, misleading advice, missed alternatives and the
cost of maintaining, checking and correcting the result. People affected
by a proposed change speak for their own experience.

**Let a challenge travel back.** Can a recipient use the idea for another
purpose, show where it breaks and offer the original team a case they
overlooked? Try the proposed response alongside the earlier method. Then
let someone who missed both conversations try unfamiliar work. Who can
now recognize when the revised method itself needs changing?

**An engineering application.** A separate Program undertaking
will develop an application to help a practitioner trace revised vendor
information into work that used a preliminary submission. Development
waits for the practitioner to describe the first case from their own
practice and materials. They decide which uses matter and direct the
comparison. The Program owner decides where the application belongs.
Engineering and acceptance decisions stay with that undertaking.
The Library allocates only its own contribution (Q9).

Ask what the participant could find and do when the revision arrived.
Where the case permits, distinguish work that needed revision, work
examined and found still usable, and work nobody has yet examined.
A missing record of earlier use can leave the answer open. Try reopening
the instrument without its originating conversation. Let the experience
challenge the Library's method, including the decision to automate a step.

T3 Code can stand in for App to exercise a selected interaction. State
which parts were simulated, which actually ran and what remains unknown
about App. The Library can supply skills, tools and a permitted example.
It acquires no project materials or responsibility for engineering
approval, operation or release. Keep private evidence with its holder.
A simulation alone establishes neither successful use in App nor benefit
in professional practice. The field case is one opportunity to learn.
The Library's validation can proceed with another authorized undertaking.

These inquiries test the Library's value in use. Limit any conclusion to
the circumstances examined. A finding of no advantage can justify
simplifying or retiring a holding. It leaves open what the participants
learned in the process.

## 7. Passage to the successor

The owner chose **one SKILL.md per method** and directed publication as
**Library v5.0.0**. This is a breaking change. The Library offers no
backwards compatibility, preservation or recovery of earlier method
packages, selection syntax or paths. Update the Library’s callers as
those routes are removed. Earlier evidence remains at its own revision. Use
[the pre-v5 requirements][previous-prd] and [Library 4.1.0][previous-edition]
as comparison sources only.

The [accepted allocation](../execution/_Decomposition/_LATEST_ACCEPTED.md)
continues with the same owners. Reconcile the affected contracts, skill
sources, tools, tests, guides and distribution under this decision. Use
the project division for the whole and the software examinations for
its executable parts. The [amendment method](../skills/scope-change/SKILL.md)
governs changes to the allocation.

The release decision grants no permission to install or run a workflow.
It establishes neither product acceptance nor consumer adoption. Keep
V1–V10 and validation in another undertaking for the owner's judgment
of the product, with unverified uses and limits visible.

**Earlier bases.** Preserve the [original successor requirements][formation-prd],
their [acceptance](https://github.com/sgttomas/chirality-library/pull/86),
the formation and withdrawal decisions and the evidence at their
original revisions. The [earlier transition obligations][old-transition]
govern outstanding work on that basis except where this decision
supersedes them. Earlier objectives O1–O5, requirements R01–R18,
criteria A1–A9 and numbered sections cited
by existing scopes refer to the
[earlier predecessor](https://github.com/sgttomas/chirality-library/blob/031716443c329e8a412071674da62bbc48703a5e/docs/PRD.md),
including its amendments. In older records *Root* can mean today's Library.

### Questions to carry into the work

[The earlier decisions](../execution/_Decomposition/PROJECT_DECOMP.md#7-open-issues)
settled Q1 and Q4 for that division. Keep their identifiers and limits.
Q5 settles method selection. Q8 distinguishes release from product acceptance.

| Question | Who decides, on what grounds and when |
| --- | --- |
| **Q1 · Mixed undertakings** | The owner chose project decomposition for the whole and the software examinations for executable parts. Preserve both responsibilities in the amendment. |
| **Q2 · Which uses need a transition path?** | Before each move, the integrating maintainer identifies actual callers, adaptations, references and shared tools. Each consumer decides its route. Apply LIB-10, including the Q5 exception. |
| **Q3 · Would an additional Library interface help?** | Before investing in an interface beyond the discovery and selection required here, the Library owner and prospective users compare it with ordinary files, direct selection and existing tools. |
| **Q4 · Preserved lenses** | Keep the three packages in `preserved/workflows/`, linked for inquiry and outside active discovery and setup. The owner decides any change to that standing. |
| **Q5 · Method selection** | The owner chose one skill per method, without compatibility, aliases or fallback. The LIB-10 exception applies only to v5.0.0. Each project owns adaptation and adoption. |
| **Q6 · Where can we support executable workflows?** | Before enabling a trial, the host owner decides the permitted server, version, access, retention, triggers and recovery. The Library owner decides which tested configurations to support before offering a definition for use. |
| **Q7 · Which new skills and further automations earn their place?** | Authors and prospective users examine the LIB-18 cases and compare existing means. The Library owner decides which contributions to publish and whether to extend coordination to setup, application construction, decomposition or reconciliation. |
| **Q8 · Edition claims** | The owner directed publication of Library v5.0.0. Qualify the candidate and state actual reader results and limits. The owner judges product acceptance separately against V1–V10, benefit and cost in use. |
| **Q9 · What does the engineering application need to do?** | Before building it, start with the practitioner's description of the vendor case. With the practitioner and those responsible for the work, establish which materials may be used, what to try, what would establish fitness and what can be shared. Leave the field result open. |

[previous-prd]: https://github.com/sgttomas/chirality-library/blob/ff817c3ef9f36642be61508d3c53e8e0e7974182/docs/PRD.md
[app-catalog]: https://github.com/sgttomas/chirality-app/blob/f0e2a5cc80d5d4d7e08bc7f322cec9c4f76fb021/methods/catalog.mjs
[app-reader]: https://github.com/sgttomas/chirality-app/blob/833bc3afa862978c32da48ee058dfb772d55de7f/apps/desktop/scripts/workflow-receipt.mjs#L140-L166
[previous-edition]: https://github.com/sgttomas/chirality-library/tree/3d7f6794cc0c180bff71706fe55ca86e71c3edaa
[formation-prd]: https://github.com/sgttomas/chirality-library/blob/2fb826235e1d7c859f2498bc3f6e21c31214a7b0/docs/PRD.md
[old-transition]: https://github.com/sgttomas/chirality-library/blob/1e8b95aad5aaf43091f57c929156c3675041289b/docs/PRD.md#7-passage-to-the-successor
[agent-skills]: https://github.com/agentskills/agentskills/blob/217be548739f21d6008915c29aefe320ea1a90af/docs/specification.mdx
[app-environment]: https://github.com/sgttomas/chirality-app/blob/f0e2a5cc80d5d4d7e08bc7f322cec9c4f76fb021/docs/PRD.md#engineering-the-environment
[app-transition]: https://github.com/sgttomas/chirality-app/blob/f0e2a5cc80d5d4d7e08bc7f322cec9c4f76fb021/docs/PRD.md#L296-L335
[t3-workflows]: https://github.com/pingdotgg/t3code/blob/7d83e0cad934e53da313b1e4e410695d9706669d/docs/user/workflows.md
[t3-policy]: https://github.com/pingdotgg/t3code/blob/7d83e0cad934e53da313b1e4e410695d9706669d/TRADEMARK.md
[t3-load]: https://github.com/pingdotgg/t3code/blob/7d83e0cad934e53da313b1e4e410695d9706669d/apps/server/src/workflows/WorkflowRuntime.ts#L806-L826
[t3-replay]: https://github.com/pingdotgg/t3code/blob/7d83e0cad934e53da313b1e4e410695d9706669d/skills/t3-workflows/SKILL.md#L361-L369
