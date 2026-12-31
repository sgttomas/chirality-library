---
name: chirality-program-system-architecture
description: How practitioners combine engineering work, evidence and agents, and how a decision on one job can improve the means of doing the next.
metadata:
  kind: explanation
  surface: reference
---
# System architecture of the Chirality Program

**Can the second crew start work at noon?** Take the [two crews in
SWBPIPE's example][pipe-case]. Each intends to remove a different
restraint from the same pipe. Each engineering study relies on the
restraint the other crew will remove. The planner has the dates. The
engineer can explain what holds the line in place. Someone at the plant
knows when the first restraint is back in service. None can answer
the question alone.

Now suppose the team nearly missed the overlap. **What could the next
team do differently?** It might be enough to add a column to the
schedule. Or the team might discover that its agent repeatedly mistakes
a planned finish for evidence that equipment is back in service.
That discovery changes what the team needs to examine.

Chirality develops the means to do both kinds of work. Practitioners
combine instruments to make a decision, then use what happened to
improve the instruments, evidence and working arrangements available
to others. The test of that improvement comes on another job. Can
someone who missed the original discussion find the grounds for the
answer, recognise when they no longer apply and change course in time?

Follow [the decision](#making-the-decision) and [a missed condition](#learning-from-a-missed-condition)
below. For each project's contribution see [the surfaces of the
Program](#the-surfaces-of-the-program). For earlier commitments and
implementations see [how the architecture changed](#how-the-architecture-changed).

This is the [Library's account](PRD.md#lib-06--keep-the-contributions-distinct-and-usable-together)
of the Program. It follows the owner's direction of 31 December 2026.
The owner cleared the descriptions of private work below for publication.
The underlying private sources remain with their custodians. Each project
decides what it undertakes, permits and releases.

## How the components connect

### Making the decision

In this **possible collaboration**, solid arrows show what people bring
to the outage decision. Dotted arrows identify the sources and plans
behind their instruments. The teams could do the comparison with two
exports, a worksheet and a call to the plant.

```mermaid
flowchart TB
    T3(["T3 Code<br/>External project"]) -.->|Frontend source| App["Chirality App"]
    Library["Chirality Library"] -.->|Selected skills| App
    T3 -.->|Hosted agent design| Pipe["SWBPIPE"]
    Local["Local operator"] -.->|Planned use without T3| Pipe
    App -.->|Planned working environment| Project["Chirality Project"]
    Pipe -->|Restraints each study needs| Compare["Engineer and planner<br/>compare the jobs"]
    Project -->|Activities and dates| Compare
    Compare -->|Potential overlap| Decision["Can the second crew start?"]
    Plant["Plant team"] -->|Actual condition| Decision
```

The engineer can revise a study and the planner can move a job. A
third change is possible even if both files stay the same. The team
could discover that the crews use different names for one restraint
and [revise the match](#designing-the-connection). App could help them
develop the comparison. They could keep using the workbook after App
closes. The diagram assumes permission to exchange selected extracts.
It establishes no live connection between the applications.

### Learning from a missed condition

Extend the example with an invented supplier amendment. It requires a
witnessed check after the first crew reinstalls its restraint and before
the second crew starts. The schedule shows installation finishing at
noon. The planner has asked an agent to check the sequence. At noon
the crew is ready but nobody has arranged for a witness. Did the agent
miss the condition, or did its warning arrive too late?

The Library proposes the following investigation. The team can pursue
one explanation at a time using an invented case, without connecting
all the projects or sharing the original job files.

```mermaid
flowchart TB
    Question["Why was the check missing<br/>from the decision?"]
    Question --> Ref["Reference Library"]
    Question --> Lib["Chirality Library"]
    Question --> Models["Models R&D"]
    Question --> Dispatch["Dispatch"]
    Question --> Fleet["Fleet"]
    Ref -->|Passage and revision| Trial["Try the comparison again"]
    Lib -->|Method| Trial
    Models -->|Candidate model| Trial
    Dispatch -->|Job timing| Trial
    Fleet -->|Availability| Trial
    Trial -->|What changed for the planner?| Root["Root examines the experience"]
    Root -->|Cleared finding| Next["Another team tries the change"]
```

**If the answer was wrong**, trace the condition from the original
page to the answer. If the database put the sentence against the wrong
revision, correct the reading and check which answers used it. If
search missed the amendment, give the agent the passage directly.
If it still treats a finish date as confirmation, try changing the
instructions with the model held fixed. Then hold the instructions
fixed and compare models.
Keep an unseen case in which the witnessed check really has occurred.
A method that always delays the second crew would miss that distinction.

**If the warning was late**, compare when a [separate worker](#what-dispatch-inherits-from-engine)
received the assignment, when it returned the finding and when the
planner saw it. An unavailable [service](#how-the-computing-environment-changes-the-design)
could have delayed the check. A completed answer could also have sat
unread. In the second case the planner might change who receives the
warning and when they look for it.

**What could the planner change?** Suppose the amendment arrived at
award. The proposed hours and price still add up. Yet the team now has
to arrange a witness, allow time for the check and reconsider the
promised start. The planner can revise the forecast. The people
responsible for the work decide whether it can proceed.

[Root][practice] can examine authorised Program work and offer a
finding to another team. This gives Root no access to client
repositories. The next team could try a change to its usual handover
at award. Did someone identify the new obligation while there was
still time to book the witness? How much extra checking did it take?
An earlier warning that nobody could act on would leave the problem
open.

### What has each application selected?

The Program owner favours [T3 Code][t3] as the common external environment
for agent work. The applications have taken different steps.

**Chirality App.** [App at `43d2b9b`][app-current] supplies a custom
frontend and a standalone HTML instrument for trying skills offline.
Its [frontend source selection][app-upstream] names T3 Code 0.1.18 at
`54edf6a`. Its [catalog reader][app-catalog] checks the complete
[pinned Library 5.4.0][app-library] and reads the 32 skills. Inserting a
brief into a draft and sending it are separate actions. These sources
identify build inputs. They cannot identify the version someone has
installed or the instructions an agent actually received.

**Chirality Project** replaces EPC Project in the Program. It is planned
as the first product built on App. Its design starts with the delivery
organisation and the practices it brings to a job. A team could develop
a proposal and execution plan, identify what survived award, and follow
a change through cost, resources and the forecast to completion. The
job must remain usable in the team's own tools without Project or App.
[App's responsibilities][app-responsibilities] leave the meaning and
control of the work with its owning application.

**SWBPIPE.** The owner's design gives the engineer three ways to
work. The engineer can operate SWBPIPE directly. A local assistant
alongside the model should be able to operate it without T3 installed.
T3 Code is central to the broader work with hosted agents, including
their conversations and coordination. Changes to the engineering work
go through SWBPIPE so it can account for what took effect.

There is a gap between that direction and the published requirements.
At `40e6e03`, [the supplier constraint][pipe-supplier] and
[REQ-078][pipe-assistant] still assign harness supply and installation
to Engine. [Engine's closeout][engine-closeout] preserves existing
selections and ends independent development. The SWBPIPE owner decides
how to reconcile the supplier and access terms. Neither App's frontend
nor a T3 provider listing establishes a working SWBPIPE integration.
[What happens when the engineer presses Stop?](#where-does-an-agents-action-take-effect)

[T3 Tools, Inc.][t3-policy] publishes T3 Code under the [MIT licence][t3-license].
[Chirality App][app-notice] is an independent, unofficial project.
T3 Tools, Inc. is not affiliated with Chirality App and does not endorse
or maintain it. Chirality's choice creates no obligation for T3 Tools, Inc.

### What should Chirality build?

Start with an existing way to do the work. Try ordinary files, a tool
the participants already use, a Chirality component or an established
service. Identify where the combination fails a concrete use, costs too
much to change or leaves an operation beyond a participant's reach.
For instance, a person may be able to inspect a result that an agent
working on the same question cannot identify. Before building another
viewer, try exposing the existing read operation through the host.
Apply the same test to software we maintain ourselves.

| What to make available | What we can reuse | What the system designer still has to settle |
| --- | --- | --- |
| A view that stays useful as work changes | Storage, transactions, queries and subscriptions | Which facts belong together, how current they must be and what a missing input means |
| An operation a person or agent can invoke | A host API, an agent harness, an existing protocol, identity and permission mechanisms | Who may do what to which revision, where that decision is enforced and how to establish the effect |
| A connection that others can continue to use | A local program, an existing application service or managed hosting | Where it runs, what must persist, who supports it and how users recover when it stops |

These are separate choices about **what to offer, what to build
and maintain, and what to operate**. An identity service can establish
who signed in. The application must still check whether that person
may issue this drawing at this revision. A project can publish a
calculation without undertaking to run it for everyone who uses it.
Before sharing a tool, try it with a second team. Can the recipient
establish what was examined, what could change and what can be recovered
after failure?

## The surfaces of the Program

A **surface** is something a participant can point to, examine and change.
It might be a pipe support, a way to compare results or an agreement
about who will check them. A component's identity comes from what people
can work on there and which distinctions they can rely on it to preserve.

| Participant | What people and agents can work on | A question it helps them ask |
| --- | --- | --- |
| [SWBPIPE][pipe-scope] | A piping design, its analytical model and the means to evaluate it | Which support, case and solve produced this force? |
| [Chirality Project](#what-has-each-application-selected) | An organisation's way of delivering work and its application on a particular job | What changed at award and which commitments does today's forecast put at risk? |
| [Chirality App][app-intent] | Instruments, applications and the working environment itself | Can we try a different method and keep using it outside this conversation? |
| [Chirality Library](PRD.md) | Reusable methods, roles, examples, checks and the Program's account of itself | Can another team examine and adapt the method? |
| [Reference Library](#learning-from-a-missed-condition) | Private engineering sources, searchable readings, tables and checks against originals | Which page and revision support this value, and what did someone check? |
| [Models R&D](#learning-from-a-missed-condition) | Model candidates, training material and comparative experiments | With the same evidence and tools, which cases does the candidate still miss? |
| [Dispatch](#what-dispatch-inherits-from-engine) | Bounded assignments to independent workers and recovery of their contributions | Did the check finish, and can the caller recover its answer after a disconnect? |
| [Root][practice] | Internal inquiry into how the Program chooses, undertakes and learns from work | Who used the change and what could they do differently? |
| [Fleet](#how-the-computing-environment-changes-the-design) (independently governed) | The machines, connections and operations supporting development | Which work would a restart interrupt? |
| [T3 Code][t3-architecture] (external) | Conversations, provider connections and coordination | What context will the next agent receive? |

The two libraries serve different purposes. A method for finding the
applicable edition can travel without the documents it was used on.
For research on those documents, Reference Library controls which
examples may be used for training, which stay apart for evaluation
and how the evidence is scored. Models R&D develops and compares
candidates. The application owner decides whether to use one. Success
at operating a solver says nothing by itself about the accuracy of
the solver or the adequacy of the model of the plant.

### How can people and agents work on the same thing?

Suppose an engineer points to a restraint in SWBPIPE and asks why its
load changed. The agent might highlight the contributing cases in the
familiar 3D view. The engineer could move a support, inspect the new
result and ask for a control to compare several positions. Even an
agent that operates the existing interface perfectly benefits from a
way to point back to the exact case it examined while the engineer
continues working.

In Chirality Project a planner might ask an agent to group jobs by the
restraint each crew needs in place. The planner could adjust the view
by hand, save it and reopen it against next week's schedule without
the conversation. A saved grouping may suffice. Discovering that the
two crews use different names could call for a new matching tool.
In both examples the practitioner can change the instrument within
limits the application provides.

The **local operator** could work with the open model. An **agent in
T3 Code** could compare the studies and schedule the team chose to
share. It needs no live access to compare exports. If the engineer
asks it to change a support, the agent and SWBPIPE need to agree on
the open model and revision. Changing focus to another window should
leave the original request attached to the work the engineer meant.

Using the same environment could let practitioners carry familiar
skills and ways of arranging an independent check between applications.
Try it with a second team. Can the checker find the same method and
examine the intended inputs without seeing the first answer? What
had to change in the interface, the agent's context or the operations
it could invoke?

### Where does an agent's action take effect?

At App's selected revision, [T3 Code's server][t3-architecture] manages
provider processes, conversations and workspace checkpoints. A
[custom frontend][t3-frontend] runs with desktop permissions. Hiding
a command cannot enforce an application's limits. The team integrating
an agent has to examine every route the agent can use, including those
outside the application's tools.

The [SWBPIPE requirements at `40e6e03`][pipe-assistant] call for direct
edits, attribution and undo of one edit or a whole request. They also
reserve file operations for the person and exclude shell and independent
file access. Those limits describe the contained assistant in that
revision. They cannot be assumed for a general T3 session. If an agent
can edit a file independently, how will the engineer know whether the
open model reflects that edit? The name of a tool cannot answer that
question.

The Library proposes adapting [SWBPIPE's interruption test][pipe-stop].
Stop an agent just before a model edit takes effect, then just after
it takes effect but before the reply arrives. The person might see the
same message twice. Can they identify the request, the revision it
addressed and the changes that took effect? Can they undo those changes
without losing a separate edit? Can a late call still change the model?

Try the same interruption while a planner saves a view proposed by an
agent. Here the planner made the save. Stopping the agent should leave
that decision intact. Check the application's record before retrying an
uncertain operation. A conversation checkpoint alone cannot settle
what happened in either application.

### What continues when a conversation moves?

Suppose the engineer revises the restraint while the first agent is
working. Another agent takes over. The engineer wants the second agent
to understand why the first study mattered, see the revision and leave
the completed edit alone. Three different things can happen.

| What changes | What can travel | What the engineer still needs to know |
| --- | --- | --- |
| The [provider changes][t3-handoff] in a T3 thread | A short conversation can travel intact. Longer ones can arrive as selected history. | May the new provider receive those earlier messages? Did the qualification survive? |
| The [thread moves to another machine][t3-move] | The conversation and eligible workspace files, including uncommitted edits | Which material may leave this machine? Can the recipient reach the actual open work? |
| A caller [delegates a check](#what-dispatch-inherits-from-engine) | A brief and selected inputs for a separate worker | Which revision did it check? Who will compare the answer with the work as it stands now? |

Receiving a conversation gives no authority over the open model. Check
the application's record of effects before continuing. A worker could
use a local model and still return text to a caller using a hosted
provider. Follow both directions of that exchange before deciding what
may be shared. A fresh question with a cleared extract may suffice.

### Where should an agent work?

The Program owner favours giving agents room to try different approaches.
Design the environment to limit the consequences of mistakes and make
recovery practical. Count the useful work a restriction would prevent
among its costs.

The practitioner should be able to choose where work runs separately
from the choice of model and reasoning effort. Three arrangements can
serve the same project.

| Arrangement | What the agent can do | What to consider |
| --- | --- | --- |
| Local environment | Work directly with the practitioner's tools and materials. | Which changes can the team recover from a backup or version history? |
| Isolated workspace | Develop an alternative in a separate copy or Git worktree. | The files can diverge while both copies still use the same accounts, services and machine. |
| Isolated machine | Install tools and change the operating environment on a separate computer or virtual machine (VM). | Shared folders, credentials and network connections determine what the work can still affect elsewhere. |

**Recoverability** concerns what can be restored. **Isolation** concerns
what an action can reach. **Disposability** concerns what can be discarded
and recreated once the useful results are safe elsewhere. Each can vary
independently. A team can keep an isolated machine for years. A temporary
worktree can still update a shared database. Restoring the worktree leaves
that update in place.

When [engineering the environment](../skills/engineer-the-environment/SKILL.md),
consider whether a backup or versioned copy suffices. For work that could affect
other projects on the same machine, consider a sandbox or container
and check which processes and resources it covers. Use a VM when the
work warrants a separate operating system. Reconsider the choice if a
useful operation is blocked, a change reaches further than intended or
the team cannot recover what matters.

In [T3 Code 0.1.18][app-upstream], the [server][t3-architecture]
owns the workspace, provider processes and terminals. [Worktrees][t3-worktrees]
separate checkouts. [Permission modes][t3-permissions] vary by provider.
A sandbox for agent commands may leave [terminal actions][t3-terminal]
and [workflow code][t3-workbooks] outside it. A [file rewind][t3-rewind] cannot undo
external actions.

[App's requirements][app-workflow-host] call for showing which server
would run a workflow. App could also let a practitioner request a
temporary environment. T3 Code documents [linked machines][t3-machines]
and a [Workflow with a machine per run][t3-worker]. The run stays on
the originating server. The agent thread runs on the linked machine.
In that example an [external helper][t3-worker-cleanup] supplies and
removes the machine. The Library has not verified provisioning or
recovery with a VM provider.

### How the computing environment changes the design

Fleet looks after the computing environment within the authority the
owner grants it. It belongs in this account because the conditions under
which Chirality develops can shape the software. A team using the
result has no implied dependency on Fleet.

Suppose two workers on separate machines obtain their model service
through one computer. Restarting it could interrupt both jobs. Fleet
can trace that dependency and establish what is available after the
restart. The assignment service can identify the jobs it admitted.
Only the application can establish whether a requested edit took effect.
Recovering one of these answers leaves the others open.

Now give the outage team a computer that can run the comparison but
cannot host the same model. Can the planner still inspect the clause,
check the dates and revise the sequence? A saved worksheet might keep
all three options open. If a remote worker is essential, the team has
to settle where the inputs can go, how long the answer can take and
who can recover interrupted work. A convenient development arrangement
can otherwise become an accidental condition of using the product.

### Who acts and who answers for the result?

Each application owns the meaning of its objects and the effects it will
permit. In SWBPIPE's design an agent can request a change to a support.
The application decides whether the edit is valid, computes the resulting
movement and relates the answer to the model. The engineer judges whether
that model represents the plant and whether the result is adequate for
the decision. The engineer can also work with the assistant closed.

Agents can originate questions, construct alternatives and act within
their assignments. People remain answerable for the commitments they
undertake. A role, a diagram or the ability to call a tool gives nobody
authority to commit another participant.
[Agency and delegation](thesis/CHIRALITY_FRAMEWORK.md#25-agency-delegation-and-accountability) ·
[Application responsibilities in the earlier Engine design](thesis/04_architecture.md#which-part-supplies-which-capability)

In the development of Chirality itself, each project's [Agent 0](thesis/04_architecture.md#45-roles-and-responsibility)
keeps the whole project in view with its owner. An agent can bring a
finding to another project. The people responsible there decide what
to do with it. Taking up a Library method leaves another team free to
organize its work differently.

## How independently developed work fits together

**Decomposition** asks what an undertaking consists of and what each
part needs. **Composition** asks what those contributions could make
possible together. One discovery during composition can change how
someone divides the work.

Consider [two crews working on the same pipe][pipe-case]. Each crew
plans to remove a different axial restraint temporarily. Each study
counts on the restraint the other crew would remove. Both restraints
carry zero load in the original case. Removing both can leave the line
free to slide. A planner looking only at the two separate studies could
miss the one case that matters to the schedule.

Three different structures meet here.

| Structure | Question | Where the answer belongs |
| --- | --- | --- |
| Work to develop SWBPIPE | Who will ensure that a result retains its identity after an edit? | The software project's requirements, division of work and checks |
| SWBPIPE itself | Which support, case and solve produced this reading? | The application's model, operations and result interfaces |
| Work carried out with SWBPIPE | When will the first restraint be back in service? | The people planning and carrying out the jobs, with evidence from the plant |

Where a project uses the Library's methods, a deliverable's
`ScopeOfWork.md` says what its contribution must achieve. Its
`deliverable.yaml` names inputs for particular uses. [Reverse
queries](../tools/deliverables/README.md) help find other contributions
that rely on it. Two projects can both have a `DEL-01-01`. Establishing
a relationship between them takes evidence about their work.
[A product's structure](../skills/software-decomp/resources/product-structure.md)
answers a different question from the organization of its development.

### What crosses a boundary

An engineer can send the planner a table. That can be the entire
interface between the two applications. For the planner to use it,
the engineer needs to identify the restraint and the condition studied.
The planner needs to match it to an activity and a time interval.
The people at the plant can challenge both readings.

| Ask about the exchange | What might go wrong |
| --- | --- |
| Which thing, in which state? | Two jobs use the same tag for different supports. A result belongs to an earlier solve. |
| Adequate for which use? | A preliminary range supports comparing layouts. Issuing one may require a confirmed value. |
| Who can act? | Selecting a cell for discussion is mistaken for permission to overwrite it. |
| What took effect? | A booking succeeds but the reply is lost. Retrying could book the crew twice. |
| Who relied on it, and when? | A correction reaches the source while the receiving plan still uses the old value. |

A source might offer only a finding and its basis. Even revealing that
a match exists can disclose protected information. The source owner
sets the terms for access, retention and further use. When the available
route cannot keep those terms, the question may have to stay open.
[Exchanging limited contributions][exchange]

### Designing the connection

Return to the two crews. Suppose each study names the restraint that
must remain in service. A small function could match the restraint to
the activity that removes it and test whether the two jobs overlap.
**The match is a design decision.** Both applications could give
correct answers while the function joins a study to the wrong job.

This function is a **mediation** between applications. Even a thin
adapter needs an author who can explain and test its interpretation.
Here the piping application identifies the support, model state and
solve. The planning application identifies the activity, schedule
alternative and dates. The author of the connection answers for the
correspondence and the meaning of the overlap it reports.

The planner could run the function locally on two exports. If several
teams need continuing access, the same comparison might become a
separately operated application. Here is one **illustrative deployment**.
It assumes that the participants choose to share the indicated inputs.

```mermaid
flowchart LR
    Engineer["Engineer's computer"] -->|Exported study| Match
    Planner["Planner's computer"] -->|Selected schedule| Match
    subgraph Service["Comparison service"]
        Match["Match and test<br/>for overlap"]
        Result[("Result with<br/>inputs and rule")]
        Match --> Result
    end
    Result -->|Possible overlap| Review["Team review"]
    Result -->|Selected finding| Other["Another application"]
```

The service operator keeps the comparison available and looks after
the state it retains. The source applications remain usable on their
own. The diagram assumes no live access to either desktop.
The [exchange example at SWBPIPE `40e6e03`][pipe-exchange] leaves export
with the engineer and places any trial of a live exchange outside the
contained assistant session described there.

Where a remote application offers an appropriate API, a client can call
it under the supplier's access rules. The service has to enforce those
rules and any revocation through every route it offers.
A desktop with no such interface would need a way to expose the work
in its running instance before a remote caller could inspect unsaved
edits. An export alone still describes the state at export.

### When would a workflow help connect workbooks?

The Library proposes a way to try [App's idea of developing the
relationship itself][app-relationships].
An engineer comparing two ways to staff a project has three independently
useful Excel workbooks. One schedules staff, one estimates coordination
hours and one prices the work. Does the schedule already allow for the
time discipline leads spend coordinating?

**Change the connection alone.** Hold the three source revisions fixed. Price each
arrangement first with all coordination hours added, then with only the
hours the engineer believes the schedule omits. If the cheaper arrangement
changes, the engineer has a reason to check the allowance with the people
who prepared the schedule. Both source calculations could be correct.
Now hold the counting rule fixed and try a revised schedule. Which
difference came from the rule and which from the new schedule?

An Excel formula may be enough. Keep calculations together when the
engineer needs immediate feedback while editing a premise. For repeated
comparisons across revisions, the engineer and an agent could develop a
[T3 Code Workflow][t3-workbooks] in App. This optional Labs feature
could run custom code to pass hours between workbooks, ask an agent
to investigate a discrepancy and wait for the engineer's choice.
The same pricing operation can serve many runs while the engineer's
question evolves. Writing inputs to a file alone gives no assurance
that Excel [recalculated the results][excel-recalc].

**Resuming and recalculating serve different purposes.** T3 Code can
[replay a completed step's stored result][t3-replay]. In App's
[restart test][app-restart] a step reads 32, the run waits and the
input changes to 48. After restart a separate read lets the test
compare both values. The test uses local variables. Excel integration
and recovery of a workbook edit remain untested in this example.
Saving a path alone would leave the earlier figure in doubt if
someone replaced the file.

Try selecting a surprising cost. Can a colleague trace it to the hours,
workbook revisions and rule actually used, then try a different rule?
If that requires opening several files each time, a custom view could
put the source figures and the rule beside the result. If a worksheet
alone suffices, the colleague can keep using it without App or a
workflow server.
[Choosing executable coordination](PRD.md#lib-16--choose-executable-coordination)

<a id="app-and-scale-as-complementary-scratchpads"></a>

### What can someone build in App?

For the earlier comparison of App and Scale, see
[how the architecture changed](#how-the-architecture-changed).

A [**scratchpad**](thesis/glossary.md#current-conceptual-and-operational-terms)
gives someone room to develop a tool while trying it on the question
at hand. App asks what instruments people can invent as they discover
what they want to do. Its [design intentions][app-roles] include
questioning who is expected to do a job and trying a different division
of work.

In [App's layout example][layout], an engineer makes a sizing worksheet
draw equipment arrangements. Could two units share a maintenance
corridor if the crews take turns? A planner could compare bookings in
Chirality Project or in the worksheet. As [App's example points out][app-corridor],
the layout can depend on an agreement nobody has undertaken to maintain.

**Now suppose inspectors need continuous access.** Two sites have
identical bookings. At one site a delivery blocks the
corridor between bookings. The comparison still answers whether the
bookings overlap. Neither schedule tells the planner whether inspectors
can get through. Someone must supply another observation or leave
that question open.

The engineer could use App to develop a comparison between bookings
and inspection records. The comparison could become a formula in the
workbook or a program the team maintains separately. The Library would
examine three different parts of that arrangement.

| Who can act? | What would expose a limit? |
| --- | --- |
| Planner developing the comparison | The planner can edit bookings but cannot show gaps in observed access alongside them. |
| Team providing the agent interaction | The person points to one site, changes focus and receives an explanation about the other. Can the team establish which record the agent received? |
| Developer connecting the records | The dates agree but the calculation used the other site's inspection. Can the developer find and correct the match? |

**Why did the planner miss the obstruction?** Perhaps the inspector
had to wait for a coordinator to pass on the warning. Keep the records
and calculation fixed and let the inspector contact the planner directly.
Does the warning arrive while the planner can still act? If so, a change
in working practice may suffice.

Now deliver both sites' records in time. Change only the inspection
record at the obstructed site. If the other site's report changes, the
developer has reason to examine the connection. Faster communication
alone would leave the wrong match in place.

What could someone [create in App and take elsewhere][app-transfer]
that would have been difficult with their [usual tools][app-compare]?
Try the instrument with another person after closing the original
workspace. They might keep the interaction, replace its implementation
and undertake to support it themselves. App can be where an idea
starts without having to run the finished application, keep its shared
history or broker changes between its users.

### Changing the working environment in App

The planner might discover that an agent keeps treating a booking as
evidence that the corridor was clear. They could try a project skill
that asks the agent to find the inspection covering the planned move and
say when it can find none. In a new session, give the agent a booking
with no inspection. Does the gap reach the planner in time to change
the job?

App's [skill requirements][app-skill] cover trying a revision,
declining it or keeping it for a fresh thread without altering the
supplied Library. Its [wider intention][app-author] is to let the
person develop even the means App supplies for building an instrument.
The planner can try a different investigation while the preceding
method remains available. A change in how the agent checks bookings
gives it no authority to relax the inspection requirement. The person
responsible for site access still decides what evidence is adequate.

A skill can guide an agent. If the agent must be unable to change
a booking, the host or service must restrict the actual write routes.
The Library's [resolver](../tools/skill_runtime/resolve_skill.py)
computes restrictions and identifies selected instructions. Its output
alone cannot establish what reached the agent or what the host enforced.
[How the Library examines changes to its own methods](PRD.md#lib-13--revise-a-holding-and-the-means-of-revising-it)

<a id="what-would-a-developer-incorporate"></a>

### What does the finished instrument need?

**Building, running and operating a service are separate decisions.**
The [piping comparison](#designing-the-connection) might use ordinary
formulas on exported tables. A developer could instead generate a
standalone program, or offer an operation in an existing application.
The code could fix a mapping at build time or let the planner select
one for a particular study. The team chooses what to retain and how
to check it after the authoring workspace closes.

A service could make the same comparison for several clients. A client
might receive only a report, with no right to inspect the underlying
files or repeat the calculation. The rule the author tried, the rule
the operator enabled and the rule that answered a request can differ.

#### What would establish that the connection works?

Suppose two activities finish at the same time. A report could show
the expected date even if the developer connected the wrong activity
to a restraint. Distinguish three questions.

| Question | Evidence to seek |
| --- | --- |
| What did the engineer intend? | An independent basis for matching each restraint to the work that removes it. |
| What did the application select? | The actual connections and rules chosen for this calculation. |
| What happened? | Which records the calculation read, which result it returned and which result the report used, to the extent each can be observed. |

Change one activity's date and check which restraint the report associates
with the change. A test derived from the same mistaken match could pass.
The engineer can check the match against the work orders. Compare the
activity and restraint identifiers observed during the calculation
with the pairs the engineer expected.

If the program reads a replacement schedule under yesterday's filename,
the builder's earlier check cannot establish what ran today. A result
made available to the report generator may never have been used.
Leave an unobserved step open.

<a id="where-would-an-agent-plane-run"></a>

### Who looks after outstanding work?

People and agents can initiate, redirect and return work across
applications. Someone must answer for work that remains outstanding.
Here is an example the Library proposes using familiar tools.

Suppose a planner and a checker agree to use an existing file service
to exchange a request, a permitted schedule extract and a reply. Once
the checker accepts the request and has the inputs, the planner could
close the desktop application. The checker could work with an agent
and return a proposal identifying the version examined or report a
problem. On reopening, the planner could compare the proposal with
the current schedule. The planning application controls any change.

The file service might retain the request and a saved reply even if
the checker's session ends. Without a reply, the planner still needs
to find out how far the check got. Redirecting future requests leaves
the earlier one with the original checker. To transfer that job, the
parties would have to agree on what remains, who takes it on and who
may see the extract. A team that needs to continue the same live session
across machines has a different requirement to examine with a provider.

### What Dispatch inherits from Engine

[Engine's assignment design][engine-assignment] let one thread entrust
work to another and inspect the return. Dispatch takes up a narrower
question. Can an agent in T3 assign a bounded task to an independent
worker, carry on with other work and recover the contribution later?
The inheritance is a design idea. The proof uses no Engine code and
creates no successor maintenance commitment.

In a private demonstration reported here with the owner's permission,
a T3 caller assigned a fixed synthetic register check to a local Pi
worker. After reconnecting, the caller could recover the same job and
its verified counts. The exercise also covered cancellation. The
verification relied on a known answer. It establishes no ability to
judge an engineering interpretation.

The wider proposal would let the caller inspect the worker's full
answer and follow up in the same worker conversation. Try it on the
[invented amendment](#learning-from-a-missed-condition). While the worker
checks one revision, issue another. Can the caller recover the earlier
finding, identify its limits and ask for the change alone? Compare
that effort with asking a colleague to check the two pages directly.
The caller still has to assess the return and bring it into the work.

## One possible composition

### What a change of date sets in motion

[Project Init][proposal] demonstrates planning and estimating for a
fictional engineering, procurement and construction (EPC) proposal,
Northbank Water Transfer. The demonstration illustrates the question
for the proposal team. It supplies no evidence of a Chirality Project
release or an integration with App.

In the demonstration, starting part of the piping stress work earlier
brings the forecast finish from Week 13.4 to Week 12. The additional
$4,800 fits the client's fee limit. The change also moves the date for
confirming suction conditions from the end of Week 5 to the end of Week 3.

**Can the lead offer Week 12?** If the Week 3 date records a need in
the schedule, the lead has a question for the process engineers. If
they have agreed to supply confirmed conditions by then, the lead has
grounds to count on that contribution, subject to the terms of the
agreement. The schedule can look identical in both cases. Look for the
supplier's undertaking and what it covers. **A need commits nobody to
supply it.**

Now extend the case. Suppose Process can supply a range in Week 3 and a
confirmed value in Week 5. The piping engineer can identify which studies
could start from the range and which cases would need repeating. The
planner can try separating those uses. The lead can compare the earlier
start with its demand for a second review. If the same reviewer is
needed elsewhere, which other decision would have to wait?

### What warrants attention now?

When producing alternatives is cheap, choosing which questions deserve
attention and testing whether the answers serve the work can take most of
the effort. An engineer can design a rule that brings a change in the
wider plan to the right task. A local finding can in turn give the
planner reason to change the plan.

Suppose a checker asks **which part of a report could change a decision
in time**. In this example the planner brings the schedule, the
supplier's offer and any findings already received into a local
comparison. No live link is needed. A query could show what the supplier
offered, what has arrived, the intended use and the deadline.
An earlier offer could open a possibility for the first time. An earlier
deadline could close it even if the supplier changed nothing.

If the comparison uses a database, a [notification][listen] could
prompt a fresh read. The checker should also be able to run the same
query at the decision point after a missed notification. Rerunning it
on an old copy still gives an answer about that copy. The comparison
must identify the records it examined and how current they were.
If a date moved and moved back, today's value alone cannot tell us
which date the planner relied on. Where the history is unavailable,
that question remains open.

Here a query alone might suffice. The engineer decides which uses
deserve attention and what evidence would settle each. The application
can apply that rule.
The result gives the checker a reason to look again and no authority to
change a schedule or promise a delivery. A new arrangement could let the
checker approach the supplier directly. Who would have to agree, and
would the answer reach the planner while there was still a choice?
[Finding a new use][discover] · [Limits of a shared view][sources]

### Does the other participant see the same work?

Imagine changing Week 5 to Week 3 in a preview and asking an agent,
*Why did the finish move?* A reference to the correct cell can still
lead to the saved Week 5 value. The host could pass the preview explicitly,
save a separate case or explain which version the agent can inspect.

Switch to a case with the same finish date but a different crew. Let the
first reply arrive last. Can the lead tell which crew the explanation
concerns before making the offer? This is a proposed test for an
interaction that could serve several applications.
[Earlier Engine trial proposal][live] · [Examining a composition](thesis/07_se_design_analysis.md#765-examining-a-composition)

## How the Program changes its own practice

### Who takes up a discovery?

The answer depends on where a distinction was lost. If a piping export
makes two solves indistinguishable, examine the exporter. If the
worksheet dropped a column, examine the worksheet. If several hosts
lose the target when a person switches views, compare how they carry
the selection. The teams may find a shared repair in an upstream tool
or a different fault in each application. A useful way to recognize
the mistake could become a Library exercise. Each owner decides what to
change and maintain.

Before maintaining separate software or building shared infrastructure,
give a second team the [corridor comparison](#what-can-someone-build-in-app)
without its author. Ask whether the inspectors can count on continuous
access. Can the team spot the missing evidence, change who can
raise a concern, keep the original use working and offer the revised
comparison as one part of a larger application? A method can travel
without carrying anyone's authority or outstanding assignments with it.

Try the same work with familiar tools, the same information and the same
opportunity to use an agent or write code. What does each approach
require the team to rediscover, rebuild and keep running?

To test whether a capability is worth sharing, try a second,
independently designed use, such as matching pipe restraints to scheduled
work. Replace the scheduling application in each case. If an existing
tool serves both uses, keep it. If both teams have to rebuild the same
missing operation, they have a specific proposal to take to a
prospective maintainer.

A discovery can also grow into a new application. In [App's example][app-kernel]
a photographer puts two accounts of a picture side by side. A historian
develops that interaction into a way of preserving disagreement between
witnesses. The comparison becomes an **application kernel** when someone
grows a new practice and its instruments from it. The interaction could
survive a complete rewrite. Its new maintainer chooses the dependencies.

### Did the improvement arrive?

Experience with Engine's decomposition and setup informed changes to
Library methods. One question for reviewers was *Which wrong result
could pass this check?*
[Learning across projects](alignment-manual/Chirality_in_Practice_Edition_3.md#learning-across-projects)

A [Library experiment](thesis/08_implementation.md#857-an-experiment-with-the-means-of-examination)
found that changing `>` to `→` could hide a missing dependency. The
checker examined zero pairs and reported the same absence of findings
as it had for a complete case. The revised checker warned about `→`.
A different separator, `⇒`, exposed a further limit. Even two runs that
each check one pair can have checked **different pairs**.
[The regression test][regression]
swaps the unread separator between two orders and checks that the
report identifies the pair examined and the one skipped.

Root can pursue the question further with evidence it has permission
to examine. Which revision did the next team select? What did the check
actually examine? Did anyone notice the omission in time to act? An
unrelated review could have found the same omission. Too many irrelevant
warnings could cost the team more than the change saved. Establishing
an improvement takes evidence from subsequent work.

### What would give us reason to redraw a boundary?

The [four perspectives](thesis/CHIRALITY_FRAMEWORK.md#32-the-four-perspectives)
can change one another in the course of a single decision. In the
proposal, distinguishing an early range from a confirmed value changes
what counts as a delivery (**ontology**). Asking which studies the
range supports exposes a need for evidence (**epistemology**). Trying
a different sequence reveals a second review (**praxeology**). Asking
whose work that review displaces can change whether the earlier finish
is worth pursuing (**axiology**).

The same inquiry applies to Chirality. A team can question the instrument
it uses, the arrangement through which it questions that instrument, and
the method it uses to judge the change. A practical test comes on the
next unfamiliar job. Can someone who missed the original conversation
discover where the method breaks down and change it without its author?
[Thesis](thesis/INTRODUCTION.md) · [The Framework's account of recursion](thesis/CHIRALITY_FRAMEWORK.md#6-the-axiom)

<a id="a-possible-design-for-scale"></a>

## How the architecture changed

The Library's [4.0.2 account][scale-earlier] described Scale as a place
to develop working arrangements. Its [4.1.0 account][two-cores] proposed
independent Engine and Scale cores for agent interaction and systems
integration.

At the time of the [closeout decision][scale-decision], the
[public guide][practice] still listed Scale in early development with
draft requirements under review. The [Engine handover][engine-closeout]
suggested Scale as a home for composition. The Program owner's decision
supersedes both that status and that suggestion. The Program plans no
dependency on Scale. The Library withdraws its two-core proposal. Its
published accounts above remain available.

The [participant table used for the Library's decomposition][earlier-participants]
recorded the earlier roles of Engine and Scale. A [later account][earlier-design]
named EPC Project and left T3 Code optional for SWBPIPE. The owner
subsequently introduced Chirality Project in place of EPC Project and
made T3 central to hosted agent work in SWBPIPE while retaining a
standalone local operator in the design. The Library can revise
[its account](PRD.md#lib-06--keep-the-contributions-distinct-and-usable-together).
Only the respective owners can change their product commitments.

**Why keep composition with the work?** In the corridor case a team can
change who warns the planner without changing any software. A developer
can repair the site match without changing anyone's job. App can be
where the team works on both. A common integration library would need
a further justification. [Compare two independent uses](#who-takes-up-a-discovery)
and ask what their developers repeatedly have to rebuild or recheck.
Include the cost of maintaining adapters and look for mistakes the
proposed solution misses. A useful shared example may be enough.

**Engine closed on 20 December 2026.** Its [closeout][engine-closeout]
identifies v0.5.0 as the last published milestone and `efd6394` as the
final development implementation. The latter includes unreleased changes
and did not receive full release qualification. There is no continuing
Engine maintenance commitment. Engine's design paper [*Chirality at scale*][scale]
remains a source for the question of how an observation can reach a
decision in time. Its [proposed inquiry][inquiry] precedes the choice of
[what to share][allocation].

In App at `a0a6299`, the [requirements][app-engine-role] specified
Engine and the [desktop source][app-pin] selected Engine v0.5.0. Later,
App at `f0e2a5c` [adapted Library 4.1.0 methods][app-previous] for its
T3 Code frontend. App then selected [Library 5.0.0][app-five] and
[Library 5.4.0](#what-has-each-application-selected) in separate changes.

<a id="how-interaction-works-in-software"></a>

## How existing applications used Engine

This section traces the implementation at the cited revisions. A **host**
is an application that incorporates Engine. It chooses the agent runtimes,
or **harnesses**, it offers and the operations it exposes. The examples
describe the earlier Engine architecture. They establish no corresponding
behaviour for T3 Code or for a future App build.

### Ports and adapters inside Engine

Engine shipped as a [Rust library][engine-intent]. An Engine host can
use its typed API directly or compose the Tauri adapter and selected
interface components into its own workspace. The core manages projects, threads, turns,
workflows, questions, approvals and a stream of events.

In [ports and adapters architecture][hexagonal], the core defines the
operations it needs at a boundary. That contract is a **port**. An
**adapter** implements it for a particular supplier. The following view
shows two ports at Engine revision [`99b36a5`][assembly]. The lines below
the ports connect them to their implementations.

```mermaid
flowchart TB
    Host["Host application"] -->|Typed Rust API| Core{{"Engine core"}}
    Core -->|Uses| Sessions["HarnessAdapter<br/>Sessions and requests"]
    Core -->|Uses| Installs["HarnessInstalls<br/>Install and update"]
    Sessions --- Codex["CodexAdapter<br/>Codex"]
    Sessions --- Native["NativeAdapter<br/>Claude Code and Antigravity"]
    Installs --- Manager["InstallsPort<br/>Managed installations"]
```

When a host calls [`start_thread`][open], the core checks the message
against the chosen harness's capabilities and calls `open` through
[`HarnessAdapter`][ports]. The assembly supplies a Codex adapter and a
separate instance of the native adapter for each of the other two
harnesses. Events flow back to the core. A [substitution test][substitution]
replaces all three with recording adapters and checks which settings
each receives. Installation and updates go through a [separate port][installs]
with its own [implementation][install-adapter].
This separation lets the core use a new supplier without learning its
protocol. The adapter still has to establish which actions it supports.

### Which version does a host use?

These selections predate the [closeout][engine-closeout].
The released [App 4.1.0][app-release] bundles Codex and [Library 3.6.1][app-release-bundle].
It selects [Engine v0.3.0][app-release-pin]. The two App revisions in
the table are development snapshots. Their selections describe builds
from those sources.

| Host source | Engine selected there | What that establishes |
| --- | --- | --- |
| [App `ae0485d`][app-engine] | [`3c044f2` · v0.3.0][app-runtime] | This desktop uses Codex alone. Its [configuration][app-config] sets `tools: None`. It supplies workflow roots and registers no application tools. |
| [App `cfa47e5`][app-new-pin] | [`c453129` · v0.5.0][app-new-engine] | The [desktop guide][app-new-guide] describes three managed harnesses. The [host][app-host] supplies workflow roots and configures neither application tools nor external servers for the Model Context Protocol (MCP). |
| [SWBPIPE `42e0bd9`][pipe-pin] | `chirality-engine-embedded` at [`9f2e390`][embedded] | The selected crate uses a [Codex-only transport][transport]. The [first-release requirements][pipe-first] call for all three harnesses. That support cannot be inferred from this dependency. |

App at `ae0485d` and the cited SWBPIPE dependency predate the
separate Engine core. Engine [replaced the separate embedded crate][replacement]
with contained sessions built on the shared adapters. Engine v0.5.0
already has the [three harness adapters][app-new-engine] shown above.
The routes below describe Engine at `99b36a5`, including its MCP bridge.
At that revision the bridge identifies the project, thread and turn
of a tool call. Keeping a conversation tied to the particular work
someone points to in another application is a [proposal for shared
attention][engine-attention] in Engine's [former roadmap][engine-direction].
The bridge alone gives a host no such guarantee.

### The host and the agent can each initiate an exchange

These routes describe Engine at [`99b36a5`][assembly].

| Initiator | Route | Who decides what happens? |
| --- | --- | --- |
| A person starts a turn | Host → Engine API → harness adapter → supplier runtime | The host offers the interaction. Engine checks the selected harness's capabilities. The person answers requests for approval. |
| An agent calls an application tool | Harness → Engine's MCP bridge → host's [tool handler][handler] | Engine checks the active turn and identifies the project, thread and turn. The host checks the operation and target, performs or refuses it and accounts for the outcome. |
| A person edits the work directly | Host control → application operation | The application applies the rules for that person and that operation. No agent turn is needed. |

**Stop and Undo answer different questions.** Stopping a turn withdraws
its authority for further calls through the bridge. An edit the host
already admitted might have taken effect even if the reply never
arrived. Check the host's state before retrying. A direct external tool
server in a standard session has its own access and cancellation rules.
A contained host supplies its own launch, isolation and transport and
limits the session to one catalog.
[Application tools][host-tools] · [Control and its limits][engine-boundary] ·
[Contained hosts][contained]

### A workflow from Library to App to Engine

Here *workflow* means a readable method in the earlier Library, distinct
from a [T3 Code Workflow](#when-would-a-workflow-help-connect-workbooks).
Follow the earlier App revision [`ae0485d`][app-basis]. The team selected
Library 3.11.0 for development and [Library 4.0.0][app-bundle] for the desktop.
The default configuration gives Engine the bundled workflows directory.
A project can supply its own methods too.

App's [workflow choice test][app-choice] supplies two methods named
`estimate`, one in a project and one in a simulated bundle. The name is
part of the fixture. The test uses a simulated Engine and records
the request to start a thread. The Engine steps below follow the Rust
source at [App's pinned revision `3c044f2`][app-engine]. The replay does
not execute them.

```mermaid
sequenceDiagram
    actor Person
    participant App as App desktop
    participant Engine
    participant Files as Workflow files
    participant Harness as Codex
    Person->>App: Preview both
    App->>Engine: Project and path
    Engine->>Files: Locate the method
    Files-->>Engine: Workflow text
    Engine-->>App: Text, source, path
    Person->>App: Choose and send
    App->>Engine: Project, message, path
    Engine->>Files: Check the chosen path
    Files-->>Engine: Workflow text
    Engine->>Harness: Start thread
    Harness-->>Engine: Thread
    Engine->>Files: Read again for turn
    Files-->>Engine: Workflow text
    Engine->>Harness: Message with workflow name, path and text
```

The [App replay][app-test] at that revision sent no turn on preview.
The outgoing request carried the chosen path in both list orders.
Engine [reads the file and extracts the name][workflow-read]. It
[checks the workflow before starting the thread][thread], then
[reads it again][turn] to [prepare the turn input][mapping]. Establishing
what a live supplier received requires evidence from that exchange.

Suppose someone replaces the file between preview and send, then restores
it. The preview, the history path and today's file can all agree while
the text sent for the turn differs. Recovering that text would require
evidence from the turn itself.

The [4.0.0 edition of this account][earlier] followed an App revision
that selected Library 3.8.0 for the desktop. The later
[development build at `cfa47e5`][app-new-bundle] selects Library 4.0.1
and [`a0a6299`][app-later-bundle] selects Library 4.1.0.
App chooses when to update. Publishing a Library edition alone leaves
existing applications on their chosen versions.

[earlier-design]: https://github.com/sgttomas/chirality-library/blob/91ecb08119ae2d12d7ed95b9599e0e5dec1b76b2/docs/SYSTEM_ARCHITECTURE.md#how-the-components-connect
[engine-assignment]: https://github.com/sgttomas/chirality-engine/blob/efd6394fd635c42fb872b397fe4e1569c794a60e/docs/assignment.md
[app-five]: https://github.com/sgttomas/chirality-app/blob/d4d9c4b0ed6b3c0e9f0614bc90583bd800a42abf/methods/library.json
[app-responsibilities]: https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/docs/PRD.md#3-the-apps-responsibilities
[t3-handoff]: https://github.com/pingdotgg/t3code/blob/54edf6af83e72fefa86c2977afdd762b9075101c/docs/user/portable-handoffs.md#L3-L12
[t3-move]: https://github.com/pingdotgg/t3code/blob/54edf6af83e72fefa86c2977afdd762b9075101c/docs/user/remote-access.md#L119-L131
[earlier-participants]: https://github.com/sgttomas/chirality-library/blob/2fb826235e1d7c859f2498bc3f6e21c31214a7b0/docs/PRD.md#lib-06--keep-the-contributions-distinct-and-usable-together
[scale-decision]: https://github.com/sgttomas/chirality-library/pull/95
[app-engine-role]: https://github.com/sgttomas/chirality-app/blob/a0a629961df4088d02b5f87a8e1a7132bdc9e2c5/docs/PRD.md#L176-L200
[app-later-bundle]: https://github.com/sgttomas/chirality-app/blob/a0a629961df4088d02b5f87a8e1a7132bdc9e2c5/apps/desktop/library.json
[app-notice]: https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/THIRD_PARTY_NOTICES.md#t3-code
[t3-policy]: https://github.com/pingdotgg/t3code/blob/e951d0e8a5d864082c8deca6ad2bce1c3992a860/TRADEMARK.md
[t3-license]: https://github.com/pingdotgg/t3code/blob/e951d0e8a5d864082c8deca6ad2bce1c3992a860/LICENSE
[app-pin]: https://github.com/sgttomas/chirality-app/blob/a0a629961df4088d02b5f87a8e1a7132bdc9e2c5/apps/desktop/src-tauri/Cargo.toml#L19
[engine-closeout]: https://github.com/sgttomas/chirality-engine/blob/c1ec19b7f59ef264c0c97d75c8042aa5941bf7e5/CLOSEOUT.md
[t3]: https://github.com/pingdotgg/t3code
[two-cores]: https://github.com/sgttomas/chirality-library/blob/3d7f6794cc0c180bff71706fe55ca86e71c3edaa/docs/SYSTEM_ARCHITECTURE.md#a-possible-design-for-scale
[app-skill]: https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/docs/PRD.md#L301-L320
[app-current]: https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/README.md
[app-catalog]: https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/methods/catalog.mjs
[app-library]: https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/methods/library.json
[app-upstream]: https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/frontend/upstream.json
[app-previous]: https://github.com/sgttomas/chirality-app/blob/f0e2a5cc80d5d4d7e08bc7f322cec9c4f76fb021/methods/catalog.mjs
[pipe-supplier]: https://github.com/sgttomas/SWBPIPE/blob/40e6e03a9c4020eff41e9f675113deb42d827d4f/docs/PRD.md#L891-L897
[pipe-assistant]: https://github.com/sgttomas/SWBPIPE/blob/40e6e03a9c4020eff41e9f675113deb42d827d4f/docs/PRD.md#L702-L742
[pipe-stop]: https://github.com/sgttomas/SWBPIPE/blob/40e6e03a9c4020eff41e9f675113deb42d827d4f/docs/PRD.md#L1155-L1172
[t3-architecture]: https://github.com/pingdotgg/t3code/blob/54edf6af83e72fefa86c2977afdd762b9075101c/docs/internals/01_architecture.md
[t3-worktrees]: https://github.com/pingdotgg/t3code/blob/54edf6af83e72fefa86c2977afdd762b9075101c/docs/user/thread-sidebar.md#working-with-threads
[t3-permissions]: https://github.com/pingdotgg/t3code/blob/54edf6af83e72fefa86c2977afdd762b9075101c/docs/user/permission-modes.md#provider-differences
[t3-terminal]: https://github.com/pingdotgg/t3code/blob/54edf6af83e72fefa86c2977afdd762b9075101c/docs/user/terminal.md#terminal
[t3-rewind]: https://github.com/pingdotgg/t3code/blob/54edf6af83e72fefa86c2977afdd762b9075101c/docs/user/composer.md#edit-an-earlier-prompt
[t3-machines]: https://github.com/pingdotgg/t3code/blob/54edf6af83e72fefa86c2977afdd762b9075101c/docs/user/remote-access.md#link-another-environment
[t3-worker]: https://github.com/pingdotgg/t3code/blob/54edf6af83e72fefa86c2977afdd762b9075101c/skills/t3-workflows/SKILL.md#L188
[t3-worker-cleanup]: https://github.com/pingdotgg/t3code/blob/54edf6af83e72fefa86c2977afdd762b9075101c/skills/t3-workflows/SKILL.md#L101-L128
[app-workflow-host]: https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/docs/PRD.md#L327-L343
[t3-frontend]: https://github.com/pingdotgg/t3code/blob/54edf6af83e72fefa86c2977afdd762b9075101c/docs/user/custom-frontends.md
[app-relationships]: https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/docs/PRD.md#int-02--compose-at-different-scales
[app-restart]: https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/tests/workflow-restart.ts
[excel-recalc]: https://learn.microsoft.com/en-us/office/client-developer/excel/excel-recalculation
[t3-workbooks]: https://github.com/pingdotgg/t3code/blob/54edf6af83e72fefa86c2977afdd762b9075101c/docs/user/workflows.md
[t3-replay]: https://github.com/pingdotgg/t3code/blob/54edf6af83e72fefa86c2977afdd762b9075101c/skills/t3-workflows/SKILL.md#L361-L369
[layout]: https://github.com/sgttomas/chirality-app/blob/a0a629961df4088d02b5f87a8e1a7132bdc9e2c5/docs/PRD.md#how-much-space-should-we-leave
[app-kernel]: https://github.com/sgttomas/chirality-app/blob/a0a629961df4088d02b5f87a8e1a7132bdc9e2c5/docs/PRD.md#where-a-new-application-begins
[app-intent]: https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/docs/PRD.md#5-product-intentions
[app-basis]: https://github.com/sgttomas/chirality-app/blob/ae0485dc40a234b3c90f1e25e5715d6390a99c54/AGENTS.md#library-source-for-the-work
[app-bundle]: https://github.com/sgttomas/chirality-app/blob/ae0485dc40a234b3c90f1e25e5715d6390a99c54/apps/desktop/library.json
[app-config]: https://github.com/sgttomas/chirality-app/blob/ae0485dc40a234b3c90f1e25e5715d6390a99c54/apps/desktop/src-tauri/src/lib.rs#L13-L51
[app-engine]: https://github.com/sgttomas/chirality-app/blob/ae0485dc40a234b3c90f1e25e5715d6390a99c54/apps/desktop/src-tauri/Cargo.toml#L19
[app-choice]: https://github.com/sgttomas/chirality-app/blob/ae0485dc40a234b3c90f1e25e5715d6390a99c54/apps/desktop/src/workflow-choice.test.tsx#L43-L101
[app-test]: https://github.com/sgttomas/chirality-app/blob/ae0485dc40a234b3c90f1e25e5715d6390a99c54/apps/desktop/README.md#check-a-workflow-choice
[app-runtime]: https://github.com/sgttomas/chirality-engine/blob/3c044f2bf11b642311bef577eda82c4abae3b5a7/README.md
[workflow-read]: https://github.com/sgttomas/chirality-engine/blob/3c044f2bf11b642311bef577eda82c4abae3b5a7/crates/engine/src/workflows.rs#L66-L81
[thread]: https://github.com/sgttomas/chirality-engine/blob/3c044f2bf11b642311bef577eda82c4abae3b5a7/crates/engine/src/threads.rs#L169-L192
[turn]: https://github.com/sgttomas/chirality-engine/blob/3c044f2bf11b642311bef577eda82c4abae3b5a7/crates/engine/src/turns.rs#L157
[mapping]: https://github.com/sgttomas/chirality-engine/blob/3c044f2bf11b642311bef577eda82c4abae3b5a7/crates/engine/src/mapping.rs#L30
[hexagonal]: https://alistair.cockburn.us/hexagonal-architecture/
[engine-intent]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/docs/PRD.md#1-purpose-and-scope
[open]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/crates/core/src/engine.rs#L323
[ports]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/crates/core/src/ports.rs#L82
[installs]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/crates/core/src/ports.rs#L236
[install-adapter]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/crates/install/src/port.rs#L24
[assembly]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/crates/engine/src/lib.rs#L115-L137
[substitution]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/crates/core/src/engine_neutral_tests.rs#L106-L130
[host-tools]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/docs/harnesses.md#application-tools
[handler]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/crates/core/src/api/app_tools.rs#L283
[engine-boundary]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/docs/PRD.md#interaction-and-control-in-other-applications
[engine-direction]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/docs/PRD.md#L3-L6
[engine-attention]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/docs/PRD.md#L233-L239
[contained]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/docs/PRD.md#contained-hosts
[live]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/docs/PRD.md#exp-02--what-changes-when-the-work-is-live
[exchange]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/docs/chirality-at-scale.md#07-what-crosses-the-boundary
[scale]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/docs/chirality-at-scale.md#02-what-grows-when-a-group-grows
[inquiry]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/docs/chirality-at-scale.md#22-commission-an-encounter-before-a-platform
[allocation]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/docs/chirality-at-scale.md#18-what-belongs-where
[pipe-scope]: https://github.com/sgttomas/SWBPIPE/blob/40e6e03a9c4020eff41e9f675113deb42d827d4f/docs/PRD.md#swbpipe-and-other-applications
[pipe-case]: https://github.com/sgttomas/SWBPIPE/blob/40e6e03a9c4020eff41e9f675113deb42d827d4f/docs/PRD.md#what-is-holding-the-line-in-place
[pipe-pin]: https://github.com/sgttomas/SWBPIPE/blob/42e0bd9970aa6f8a10626aef10148bbedf56371f/apps/desktop/src-tauri/Cargo.toml#L22
[pipe-first]: https://github.com/sgttomas/SWBPIPE/blob/42e0bd9970aa6f8a10626aef10148bbedf56371f/docs/PRD.md#L690-L699
[embedded]: https://github.com/sgttomas/chirality-engine/blob/9f2e3906628793b84bc79c06a1f4ad7e28ea328c/crates/embedded/src/lib.rs#L1-L3
[transport]: https://github.com/sgttomas/chirality-engine/blob/9f2e3906628793b84bc79c06a1f4ad7e28ea328c/crates/embedded/src/types.rs#L23-L26
[replacement]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/docs/embedding.md#L3-L11
[proposal]: https://chirality.ai/project-init
[practice]: https://chirality.ai/tools#practice
[scale-earlier]: https://github.com/sgttomas/chirality-library/blob/04ba708ff4a7570b6ac6c9385c7d6aa2d3f9d9ef/docs/SYSTEM_ARCHITECTURE.md#app-and-scale-as-complementary-scratchpads
[earlier]: https://github.com/sgttomas/chirality-library/blob/7dc549a87776d7963b3c512811d9d033262d0db9/docs/SYSTEM_ARCHITECTURE.md#a-workflow-from-library-to-app-to-engine
[regression]: https://github.com/sgttomas/chirality-library/blob/7dc549a87776d7963b3c512811d9d033262d0db9/tools/validation/test_validate_setup_crosschecks.py#L724-L762
[app-host]: https://github.com/sgttomas/chirality-app/blob/cfa47e5d7c2bce7be2ee712fed944e1420371d35/apps/desktop/src-tauri/src/lib.rs#L41-L75
[app-new-pin]: https://github.com/sgttomas/chirality-app/blob/cfa47e5d7c2bce7be2ee712fed944e1420371d35/apps/desktop/src-tauri/Cargo.toml#L19
[app-new-engine]: https://github.com/sgttomas/chirality-engine/blob/c453129dd3ef078bbe10ebc1a93c69133d566558/crates/engine/src/lib.rs#L125-L138
[app-new-guide]: https://github.com/sgttomas/chirality-app/blob/cfa47e5d7c2bce7be2ee712fed944e1420371d35/apps/desktop/README.md#L23-L29
[app-new-bundle]: https://github.com/sgttomas/chirality-app/blob/cfa47e5d7c2bce7be2ee712fed944e1420371d35/apps/desktop/library.json
[app-transfer]: https://github.com/sgttomas/chirality-app/blob/a0a629961df4088d02b5f87a8e1a7132bdc9e2c5/docs/PRD.md#L404-L416
[app-author]: https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/docs/PRD.md#L493-L517
[app-roles]: https://github.com/sgttomas/chirality-app/blob/a0a629961df4088d02b5f87a8e1a7132bdc9e2c5/docs/PRD.md#L441-L455
[app-corridor]: https://github.com/sgttomas/chirality-app/blob/a0a629961df4088d02b5f87a8e1a7132bdc9e2c5/docs/PRD.md#L112-L148
[app-compare]: https://github.com/sgttomas/chirality-app/blob/a0a629961df4088d02b5f87a8e1a7132bdc9e2c5/docs/PRD.md#L760-L780
[pipe-exchange]: https://github.com/sgttomas/SWBPIPE/blob/40e6e03a9c4020eff41e9f675113deb42d827d4f/docs/PRD.md#L1045-L1067
[listen]: https://www.postgresql.org/docs/17/sql-listen.html
[discover]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/docs/chirality-at-scale.md#12-spend-intelligence-where-it-changes-the-decision
[sources]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/docs/chirality-at-scale.md#08-let-the-sources-stay-different
[app-release]: https://github.com/sgttomas/chirality-app/blob/2560a6c6ebcb9596730c335125439587a71478ea/apps/desktop/README.md#L8-L21
[app-release-bundle]: https://github.com/sgttomas/chirality-app/blob/2560a6c6ebcb9596730c335125439587a71478ea/apps/desktop/library.json
[app-release-pin]: https://github.com/sgttomas/chirality-app/blob/2560a6c6ebcb9596730c335125439587a71478ea/apps/desktop/src-tauri/Cargo.toml#L19
