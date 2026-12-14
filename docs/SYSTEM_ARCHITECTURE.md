---
name: chirality-program-system-architecture
description: How people and agents work across the Chirality Program, what each component owns and how a discovery can change the means of working.
metadata:
  kind: explanation
  surface: reference
---
# System architecture of the Chirality Program

In the Chirality Program, people and artificial agents develop software
and carry out projects together. They can change their instruments, their
understanding of the work and the way they organize while a decision is
still open. What they discover can give another team the means to
undertake something neither team had anticipated.

## What a change of date sets in motion

An engineering lead brings the forecast finish forward from Week 13.4 to
Week 12. The extra $4,800 fits the client's fee limit. Moving the work has
also moved a deadline for someone else. The process engineers would have
to confirm suction conditions by the end of Week 3 instead of Week 5.
**Who can now offer what to whom?** [Project Init, a fictional EPC proposal](https://chirality.ai/project-init)

The planner can vary the sequence. Process decides what it can supply.
The piping engineer judges which studies can proceed on that basis.
The lead decides what the team can promise. The calculation can be right
while the offer is still open.

**The relationship between contributions can itself become a subject of
work.** The team can change the timing and terms of the exchange while
each discipline retains authority over its own contribution.

This account describes the [parts](#the-surfaces-of-the-program),
[what they exchange](#what-crosses-a-boundary), a [software
path](#how-interaction-works-in-software) and [how experience can change
the architecture](#how-the-program-changes-its-own-practice). Each
project defines its own requirements, implementation and releases.

## The surfaces of the Program

A **surface** is what a participant can point to, examine and act upon.
An engineer points to a bar on a schedule. Given access to the underlying
activity, an agent can try another sequence and point back to the input
that now governs the finish. If the comparison conceals that input, either
participant can suggest changing the comparison itself.

| Component and domain | Surface | Experiment |
| --- | --- | --- |
| **Library** · understanding | A distinction expressed in an argument, example, lesson, method or executable check | Find a case where a stated need has been mistaken for a supplier's promise. Revise how the distinction is taught and tested. |
| **App** · production | The material someone is working on and the instruments they use to shape it | Put the two schedules side by side. Make a control that shows which inputs would have to arrive earlier. |
| **Engine** · interaction | The connection between a conversation, the work indicated and the operations a participant can reach | Let a person indicate a particular activity and an agent point back to its driving input. Change the harness and examine what still works. |
| **Scale** · collective agency | Who counts on whom, for what, on which terms and with what room to intervene | Let the checker approach Process directly. Try the next job when the person who usually arranges the exchange is unavailable. |
| **Root** · learning from experience | The relationship between an intended improvement, the work actually done and its consequences | Follow a revised check into use. Find out whether it exposed a missed input in time and who now carries the work of checking. |
| **EPC** · capital projects | The design basis, work, estimate, resources and sequence of an engineering, procurement and construction project | Vary the availability of an input and see which dates and costs move. Keep the basis of the original offer. |
| **SWBPIPE** · piping engineering | A physical arrangement, its analytical model, load cases, results and criteria for use | Change a support condition and trace the effect to an equipment connection. Ask which condition actually holds in the plant. |

The first five concerns recur inside the last two. A piping engineer
can develop an instrument, organize a review and teach a colleague what
to look for, all in the course of investigating a line. The ability to
do this can come from several programs working together. SWBPIPE can
concentrate on what gives a piping result its engineering meaning.

These components are peers as subjects of development. Their software
dependencies are directional. App embeds Engine. Another host can embed
Engine without App. A team can use a Library method with its own tools.
A planner and an engineer can work from an exported table. No central
service, shared project database or installation of all seven components
is required for these exchanges.

The Library, App, Engine and SWBPIPE have public sources. App's first
instrument is Workflow. Its broader scratchpad is a design direction.
SWBPIPE's requirements describe a rebuild. Project Init illustrates EPC
work. Root is a private practice and toolset for examining Chirality's own
work. Chirality at Scale is a private application in early development.
[Public project guide](https://chirality.ai/tools) · [App's product intentions][app-intent] ·
[SWBPIPE's scope][pipe-scope]

### Who acts and who answers for the result?

Agency shows up in what a participant can originate, try, question or
decline. An agent can notice a constraint the lead overlooked, construct
a rival schedule and test it within its assignment. The lead can change
the question, work on the schedule directly or entrust further work to
the agent. The people who undertake a commitment answer for it. Software
can make the grounds for their judgment accessible. The record of a
decision tells us little by itself about the quality of that judgment.
[Agency and delegation](thesis/CHIRALITY_FRAMEWORK.md#25-agency-delegation-and-accountability)

In the development of Chirality itself, a project's Agent 0 works with
the owner to keep purpose and commitments in view. An agent can carry a
finding to the people responsible for another project. They decide what
to do about it there. This is one way of organizing the work. A person
opening a Library book or using a piping calculation can choose their
own arrangement. [Roles in the Library](thesis/04_architecture.md#45-roles-and-responsibility)

### One possible composition

In this extension of the fictional proposal, the arrows show what people
could exchange. Some exchanges can happen in conversation. For Root's
inquiry the team invents a case that reproduces the difficulty without
sharing project material.

```mermaid
flowchart TB
    L["Library"] -->|Comparison method| A["App"]
    A -->|Working comparison| E["EPC proposal team"]
    S["Group using Scale"] -->|Proposed roles| E
    D["Process engineers"] -->|Early range| P["Piping engineer with SWBPIPE"]
    P -->|Affected cases| E
    E -->|Invented case| R["Root"]
    R -->|Finding| L
    E -->|Selected input| H["Agent through Engine"]
    H -->|Sequence to try| E
```

Suppose Process can supply a range in Week 3 and a confirmed value in
Week 5. The stress engineer can ask whether the range suffices to compare
layouts and which cases must be run again before issue. The planner can
now try separating those two uses. The lead may discover that the
valuable new capability is **finding the smallest part of a future result
that could change a decision in time**.

**App and Scale work on different aspects of that discovery.** In App a
planner might make an instrument for splitting a delivery into an early
finding and a later report. In Scale the participants could try different
arrangements for requesting, checking and supplying the early finding.
If the checker is already fully occupied, the team may need a way to
compare demands across jobs. Trying an organization has changed what
the instrument needs to show.

The same arrangement can be turned on the Program. People could use App
to devise the first instrument for trying an organization, and use that
organization to develop App. Engine could serve both as a dependency of
Scale and as a way for people in other applications to participate.
Those possibilities leave each host free to decide which exchanges to
support.

## What crosses a boundary

A **surface** gives someone a way to work. An **interface** states what
one party makes available to another and what can be relied on across the
boundary. One surface can draw on several interfaces. A drawing, a
spreadsheet and an agent tool can all expose the same operation.

The same questions arise over a file handed across a desk and a live
call. How much needs to travel depends on the intended use.

| Question | Where the answer comes from | A failure the distinction exposes |
| --- | --- | --- |
| Which thing? | The source identifies the subject, context and revision or run. The recipient establishes the match to its own subject. | Two projects use the same tag for different equipment. A single model revision can have several solves. |
| Adequate for what? | The provider states what the contribution establishes and its limits. The recipient states the condition for this use. | A preliminary dimension supports layout. A decision to issue still needs certified loads. |
| Who may act? | A person or institution delegates authority. The host checks the caller, target and current terms where it controls the operation. | Selecting a cell to discuss it is mistaken for permission to overwrite it. |
| What took effect? | The system that performed the operation can supply evidence of its effect. The recipient can establish what reached them. | A reply is lost after a booking is made. Retrying could book the crew twice. |
| Who counted on it? | The receiving work, its history and the people involved show actual use and outstanding commitments. | A corrected source is available while a proposal still quotes the earlier result. |

An export may carry the entire exchange. A permitted query may disclose
only a finding and its basis. The source sets terms for discovery, use,
retention and onward disclosure. What it can enforce depends on the route.
Even a match count can disclose the existence of protected material. If a
necessary restriction cannot be kept, that exchange may have to end with
the question open. [Exchanging limited contributions][exchange]

Consider what happens if the client moves a decision from Friday to
Wednesday. An unchanged Thursday delivery may still be useful for design
and arrive too late to inform the offer. Reconstructing an earlier
decision calls for the deadline in force then and what the lead could
establish at the time. That can differ from what a later reader can recover.

## How interaction works in software

### A workflow from Library to App to Engine

At App revision `ed438a871`, the development instructions select Library
3.11.0 for project work. The desktop build selects Library 3.8.0 for its
bundle and Engine `3c044f2bf` for its agent connection. Updating the
team's working methods can therefore leave a user's choice of methods
exactly as it was.
[Development basis][app-basis] · [Bundle selection][app-bundle] ·
[Engine dependency][app-engine]

The sequence follows the source for a new thread. App's desktop test
supplies two methods called `estimate`, one in a project and one in a
simulated bundle. A person can read both before choosing one.

```mermaid
sequenceDiagram
    actor Person
    participant App as App desktop
    participant Engine as Engine
    participant Files as Workflow files
    participant Harness as Codex
    Person->>App: Preview each estimate method
    App->>Engine: Read by selected path
    Engine->>Files: Resolve in configured roots or the project
    Files-->>Engine: Name and body
    Engine-->>App: Document with source and path
    Person->>App: Choose one method and send
    App->>Engine: Project, message and chosen path
    Engine->>Files: Read the selected workflow for this turn
    Files-->>Engine: Name and body
    Engine->>Harness: Turn input with workflow name, path and text
```

The App test checks which path the client sends and that preview alone
sends no turn. Engine's source shows the subsequent read and how it
prepares the supplier input. The history view recovers a workflow path.
Suppose someone replaces the file between preview and send, then
restores it. The preview, the later file and the path can agree while
the instructions supplied for the turn differ. Reconstructing what the
agent received would require evidence of the text supplied at the time.
[App test and its limits][app-test] ·
[Turn preparation][turn] · [Message and history mapping][mapping]

### The host and the agent can each initiate an exchange

At Engine revision `d55b5d3`, an application can embed Engine and drive
an agent harness (the supplier's runtime) through a typed Rust API.
During a turn the agent can call an operation the application offers
through Engine's tool bridge. The host knows what a valid edit to its
model means. Engine knows which project, thread and turn made the call.

Engine uses a property of [hexagonal architecture][hexagonal] here.
The core defines a **port**, the operations it needs from a harness.
For example, when a host calls `start_thread`, the core checks the
message against the harness's declared capabilities and calls `open`
through the port. An **adapter** translates between that contract and
a supplier's protocol. The assembly supplies adapters for Codex, Claude
Code and Antigravity. The core depends on the port and can run against a
recording adapter without a desktop or live supplier.
[Starting a thread][open] · [Core ports][ports] · [Assembly][assembly] ·
[Substitution tests][substitution]

Look from the host's side and the agent connection is itself one route
into the application's operations. A button and a tool call can reach
the same calculation. The owner of the calculation can change its
implementation behind that boundary. A different route still has to
preserve the intended target, units, limits and effects. A route available
to a person may be closed to an agent. [Host operations][host-tools]

The participants can also develop a new operation. To show the cost of
one day's delay they might compose existing reads. To price a different
overtime rule they may have to change the calculation itself. An agent
could try it in a copy. Adding it to a shared product brings a decision
for the host's owner about the rule, the interpretation of earlier
estimates and the new ways a caller could change the work.
[Where the catalogue ends](thesis/04_architecture.md#where-the-catalogue-ends)

The boundary matters most when the exchange changes course. Stopping a
turn withdraws its authority for further calls through the bridge. The
host remains responsible for work it already admitted. If a reply goes
missing, the host's state may settle the outcome. Where it cannot, the
outcome remains unknown. A direct connection to an external server has
its own access and revocation rules. A contained host supplies its own
launch, isolation and transport. [Engine's authority boundaries][engine-boundary]

### Does the other participant see the same work?

Imagine moving the Process input from Week 5 to Week 3, previewing the
schedule and asking an agent, *Why did this move?* A reference to the
right cell can still lead to the saved Week 5 value. The unsaved value and
the other inputs used in the preview matter. A useful exchange could
pass the alternative explicitly, save a separate case or tell the person
which version the agent can inspect.

Try the exchange again while switching to a second case with the same
finish date but a different crew. Let the first answer arrive last.
Which case does the explanation concern? What could the person copy into
an offer while waiting? An application can display the right date
throughout and still lead someone to promise the wrong crew.
[Proposed live interaction trials][live] · [Examining a composition](thesis/07_se_design_analysis.md#765-examining-a-composition)

## How independently developed work fits together

**Decomposition** asks what an undertaking consists of and what each part
needs. **Composition** asks what can be accomplished by bringing selected
contributions together, including uses their authors never envisaged.
Experience with a composition can give a team reason to divide the work
differently.

For a team changing how a piping result travels, three structures matter.

| Structure | What it describes | Example |
| --- | --- | --- |
| The work of developing a product | Its purpose, deliverables, needs and examinations | A developer must preserve the identity of a result after the model changes. |
| The product | Modules, the decisions they hide and the interfaces they offer | A result reader identifies the model state and the particular solve behind a support load. |
| Work undertaken with the product | The participants' own objects, conditions and responsibilities | A piping engineer decides which load case applies. A planner establishes which activity depends on that support. |

Where a project uses the Library's methods, its requirements and
decomposition lead to a deliverable's `ScopeOfWork.md` and
`deliverable.yaml`. The scope says what would be adequate. The declaration
identifies inputs for particular uses and points to relevant work and
checks. Reverse queries find declared consumers. **A need commits nobody
to supply it.** Two projects can both have a `DEL-01-01`. Relating them
takes evidence about their contributions. A person can also offer an
ordinary worksheet without adopting this layout.
[Deliverable queries](../tools/deliverables/README.md) ·
[Product structure](../workflows/software-decomp/resources/product-structure.md)

Consider two crews, each temporarily removing a different axial restraint
from the same pipe. Each separate study counted on the restraint the other
crew will remove. Both restraints originally carried zero load. With both
gone the line may be free to slide. The circumstance that needs
examination belongs to the **combination**. The piping engineer can model
it. The planner can try a different sequence. The people at the plant can
establish what will actually be in service. [SWBPIPE's worked question][pipe-case]

An organization can hide a similar dependency. Every feasible sequence
may assume the same lead will work late. One evening's help can explain
why the team expects it again. Only the lead can say what they are
offering now. A commitment can expand what others can undertake. A
mistaken presumption can consume the lead's freedom to do anything else.
[Collective agency and the cost of participation][scale]

One test for Scale would be to let the group try another division of
work and offer its combined contribution to someone else. Now replace
the coordinator. Can the newcomer discover what the group undertook,
challenge an assumption and reach the person relying on it before the
decision? If the group disbands, someone may still be relying on its
earlier promise. Membership, authority to speak for the group and
outstanding obligations can change independently.

## How the Program changes its own practice

### Who takes up a discovery?

A discovery can start anywhere. If two solves become indistinguishable
in a piping export, the exporter needs attention. If the receiving
worksheet discarded the distinction,
the repair belongs there. If different hosts keep losing the target of a
question when focus changes, there may be an interaction worth developing
in Engine. A method for finding the error may be worth teaching through
the Library. Each owner decides which change to take up.

In App's design example a photographer puts two accounts of a picture
side by side after a neighbour disputes where it was taken. A historian
takes up the interaction to preserve disagreement between witnesses.
What the photographer made becomes an
**application kernel** when someone grows another practice and its tools
from it. The interaction might survive a complete rewrite. Whether anyone
undertakes to maintain a product is a separate question.
[App's example][app-kernel]

### Did the improvement arrive?

Experience with Engine's decomposition and setup informed changes to
Library methods. One new question for a reviewer was which wrong result
could pass the proposed check.
[Learning across projects](alignment-manual/Chirality_in_Practice_Edition_3.md#learning-across-projects)

In a subsequent trial, three deliverables had to be worked in order.
With `>` between their IDs, the setup checker examined both adjacent
pairs. When the last deliverable's need for the second was removed, the
checker caught it. Changing just the separator to `→` hid the omission.
The checker examined zero pairs and reported the same absence of findings
as it had for the complete case. The revised checker warns when it
recognizes an order declaration it cannot read.
[Original comparison](thesis/08_implementation.md#857-an-experiment-with-the-means-of-examination) ·
[Regression case][regression]

The repair raises a question of the kind Root examines. Did the next team
select the revision, run the check on the relevant material, notice the
warning and do something useful with it? A team may have another way to
find the problem. Having to investigate irrelevant warnings can consume
the time a reviewer needed to pursue it. The effect on practice needs
evidence where people do the work.

The Library can preserve the question, an explanation, a counterexample
and a way to try it. Its own methods are open to the same examination.
Publication makes a revision available. Each project chooses what to
adopt, and a practitioner can take up the idea in a different form.
This is how an experience in one undertaking can change what the next
person has an opportunity to notice.

### What would give us reason to redraw a boundary?

The [four perspectives](thesis/CHIRALITY_FRAMEWORK.md#32-the-four-perspectives)
apply to the architecture itself. In the proposal, treating a range and
a confirmed value as one delivery hid a choice (**ontology**). Asking
which studies each could support exposed the need for evidence
(**epistemology**). Trying a different sequence exposed the demand for
early review (**praxeology**). Whether the earlier finish justified
displacing another job brought the people affected into the choice
(**axiology**). Their answer could change what the team counts as a
delivery in the first place.

This is one way agency can develop through its exercise. A practitioner
can discover a possibility by changing an instrument. A group can change
how it discovers possibilities. When the inquiry reaches the very means
by which the group judges a change, it becomes recursive. A stronger
claim, that the group has improved, rests on what happens in subsequent
work, including failures the revised examination might miss.
[Thesis](thesis/INTRODUCTION.md) · [The Framework's account of recursion](thesis/CHIRALITY_FRAMEWORK.md#6-the-axiom)

For the proposal lead, the immediate test is whether someone could still
change the offer when the Week 3 assumption came to light. For the
Program, a further test comes on an unfamiliar job. Can someone who
missed the original conversation discover where the earlier method
breaks down and change it without its author?

[app-kernel]: https://github.com/sgttomas/chirality-app/blob/ed438a871b14d88dec4de630c64a89e959cc16b7/docs/PRD.md#where-a-new-application-begins
[app-intent]: https://github.com/sgttomas/chirality-app/blob/ed438a871b14d88dec4de630c64a89e959cc16b7/docs/PRD.md#5-product-intentions
[app-basis]: https://github.com/sgttomas/chirality-app/blob/ed438a871b14d88dec4de630c64a89e959cc16b7/AGENTS.md#library-source-for-the-work
[app-bundle]: https://github.com/sgttomas/chirality-app/blob/ed438a871b14d88dec4de630c64a89e959cc16b7/apps/desktop/library.json
[app-engine]: https://github.com/sgttomas/chirality-app/blob/ed438a871b14d88dec4de630c64a89e959cc16b7/apps/desktop/src-tauri/Cargo.toml#L19
[app-test]: https://github.com/sgttomas/chirality-app/blob/ed438a871b14d88dec4de630c64a89e959cc16b7/apps/desktop/README.md#check-a-workflow-choice
[turn]: https://github.com/sgttomas/chirality-engine/blob/3c044f2bf11b642311bef577eda82c4abae3b5a7/crates/engine/src/turns.rs#L157
[mapping]: https://github.com/sgttomas/chirality-engine/blob/3c044f2bf11b642311bef577eda82c4abae3b5a7/crates/engine/src/mapping.rs#L30
[hexagonal]: https://alistair.cockburn.us/hexagonal-architecture/
[open]: https://github.com/sgttomas/chirality-engine/blob/d55b5d3b51d7e2e381c4edc24d0d4b0011f95837/crates/core/src/engine.rs#L323
[ports]: https://github.com/sgttomas/chirality-engine/blob/d55b5d3b51d7e2e381c4edc24d0d4b0011f95837/crates/core/src/ports.rs#L82
[assembly]: https://github.com/sgttomas/chirality-engine/blob/d55b5d3b51d7e2e381c4edc24d0d4b0011f95837/crates/engine/src/lib.rs#L115
[substitution]: https://github.com/sgttomas/chirality-engine/blob/d55b5d3b51d7e2e381c4edc24d0d4b0011f95837/crates/core/src/engine_neutral_tests.rs#L106
[host-tools]: https://github.com/sgttomas/chirality-engine/blob/d55b5d3b51d7e2e381c4edc24d0d4b0011f95837/docs/harnesses.md#application-tools
[engine-boundary]: https://github.com/sgttomas/chirality-engine/blob/d55b5d3b51d7e2e381c4edc24d0d4b0011f95837/docs/PRD.md#interaction-and-control-in-other-applications
[live]: https://github.com/sgttomas/chirality-engine/blob/d55b5d3b51d7e2e381c4edc24d0d4b0011f95837/docs/PRD.md#exp-02--what-changes-when-the-work-is-live
[exchange]: https://github.com/sgttomas/chirality-engine/blob/d55b5d3b51d7e2e381c4edc24d0d4b0011f95837/docs/chirality-at-scale.md#07-what-crosses-the-boundary
[scale]: https://github.com/sgttomas/chirality-engine/blob/d55b5d3b51d7e2e381c4edc24d0d4b0011f95837/docs/chirality-at-scale.md#02-what-grows-when-a-group-grows
[pipe-scope]: https://github.com/sgttomas/SWBPIPE/blob/ee99bb2ec35e2d5143e38e663d7dbb2fa2f9022b/docs/PRD.md#swbpipe-and-other-applications
[pipe-case]: https://github.com/sgttomas/SWBPIPE/blob/ee99bb2ec35e2d5143e38e663d7dbb2fa2f9022b/docs/PRD.md#what-is-holding-the-line-in-place
[regression]: https://github.com/sgttomas/chirality-library/blob/26a84c10b31227b9242c52c2a41636499c1772b4/tools/validation/test_validate_setup_crosschecks.py#L487
