---
name: chirality-program-system-architecture
description: How independent applications embed Chirality Engine, how people and agents develop their instruments and organizations, and how experience travels between projects.
metadata:
  kind: explanation
  surface: reference
---
# System architecture of the Chirality Program

Chirality helps people and agents develop **the work and the means of
doing it** together. An engineer can change a design, invent an instrument
for comparing designs and change who gets to question the comparison.
Any of those discoveries can give someone else a way to begin a new
undertaking.

**Chirality Engine connects applications and agents in both directions.**
An application can direct an agent through Engine. The agent can call
operations the application offers. Engine supplies ways for the person
and the agent to examine the same work and act on it together.

## How the components connect

A **host** is an application that embeds Engine. A **harness** is the
supplier's runtime for an agent. A host can offer several harnesses and
choose which of its own operations to make available to them. The host
decides what people can do directly with the agent closed.

```mermaid
flowchart TB
    subgraph Hosts["Independent applications"]
        App["Chirality App<br/>Instruments"]
        Scale["Chirality at Scale<br/>Organizations"]
        EPC["EPC Project<br/>Capital projects"]
        Pipe["SWBPIPE<br/>Piping systems"]
    end
    App ---|Source| Engine
    Scale -.-|Proposed| Engine
    EPC ---|Public guide| Engine
    Pipe ---|Source| Engine
    Engine{{"Chirality Engine<br/>Agent interaction"}}
    Engine --- Codex["Codex"]
    Engine --- Claude["Claude Code"]
    Engine --- Anti["Antigravity"]
    Library["Library"] <-->|Methods and examples| Hosts
    Root["Root"] <-->|Evidence and findings| Hosts
```

**The lines to Engine show how applications use it.** Each
host embeds the Engine parts it needs at a revision it chooses. The
diagram shows that design once. Two applications on the same machine
can run different versions. A [new host][standalone] can run an agent
with Engine and a supported harness, independently of App, Library,
Root and Scale. No central Engine service is required.

The labels distinguish three kinds of evidence.

- **Source.** The [App configuration][app-config] and [SWBPIPE dependency][pipe-pin]
  identify integrations we can inspect in public code.
- **Public guide.** The [Program guide](https://chirality.ai/tools#engine)
  places Project Init over Engine. The [demonstration][proposal] illustrates
  the planning work. Neither provides a source revision for the EPC
  application or identifies the version of Engine it uses.
- **Proposed.** The dotted line shows [one way Scale could participate](#app-and-scale-as-complementary-scratchpads).

The arrows show **what people can exchange across projects**. A team
can take up a Library method, find an exception and offer the case back.
Root can examine an authorized example and bring a finding to the project
that can act on it. These exchanges can also involve Engine, Library and
Root themselves. They require neither a shared database nor automatic
reporting by any application.

This is the [Library's account of the Program](PRD.md#lib-06--keep-the-contributions-distinct-and-usable-together).
Each project decides what it undertakes, permits and releases. SWBPIPE's
[requirements][pipe-scope] describe a rebuild. App's wider scratchpad is a
[design direction][app-intent]. [Root is an active internal practice and
Scale is in early development][practice]. Both are private.

## The surfaces of the Program

A **surface** is something a participant can point to, examine and change.
It might be a pipe support, a way to compare results or an agreement
about who will check them. A component's identity comes from what people
can work on there and which distinctions they can rely on it to preserve.

| Component | What people and agents develop | A question it helps them ask |
| --- | --- | --- |
| [App][app-intent] | A general-purpose scratchpad for developing instruments and new applications. Workflow is the first instrument. | Could we turn the comparison we just made into a control we can use again? |
| [Scale][practice] | A proposed scratchpad for developing relationships, organizations and collective agency. | Could the people affected challenge the decision in time, even if the usual coordinator is away? |
| [EPC Project][proposal] | A capital project and the means to engineer it, including its scope, estimate, resources and schedule. | Which assumption about engineering work makes this completion date possible? |
| [SWBPIPE][pipe-scope] | A piping design, its analytical model and the means to evaluate it. | Which support, load case and model state does this force belong to? |
| [Engine][engine-intent] | Reusable ways for people and agents to interact over work in a host application. | Can an agent act on the item the person indicated and show what took effect? |
| [Library](PRD.md) | Understanding expressed in roles, methods, checks, examples, teaching materials and the Program's account of itself. | Can another team use the method, recognize a limit and teach us something we missed? |
| [Root][practice] | Chirality's capacity to choose undertakings, carry them out and learn from their consequences. | Who actually used the change and what could they do differently as a result? |

### Who acts and who answers for the result?

A host owns the meaning of its objects and the effects it will permit.
Engine can carry a request to change a support. SWBPIPE defines a valid
edit, computes the resulting movement and relates the answer to the
model. The engineer judges whether that model represents the plant and
whether the result is adequate for the decision. The engineer can also
work with the assistant closed.

Agents can originate questions, construct alternatives and act within
their assignments. People remain answerable for the commitments they
undertake. A role, a diagram or the ability to call a tool gives nobody
authority to commit another participant.
[Agency and delegation](thesis/CHIRALITY_FRAMEWORK.md#25-agency-delegation-and-accountability) ·
[Application responsibilities](thesis/04_architecture.md#which-part-supplies-which-capability)

In the development of Chirality itself, each project's [Agent 0](thesis/04_architecture.md#45-roles-and-responsibility)
keeps the whole project in view with its owner. An agent can bring a
finding to another project. The people responsible there decide what
to do with it. Taking up a Library method leaves another team free to
organize its work differently.

## How interaction works in software

### Ports and adapters inside Engine

Engine is a [Rust library][engine-intent]. A host can use its typed API
directly or compose the Tauri adapter and selected interface components
into its own workspace. The core manages projects, threads, turns,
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

Both hosts below select Engine revisions that predate the ports and
adapters shown above. A capability added to Engine reaches a host only
when the host adopts a version that supplies it.

| Host source | Engine selected there | What that establishes |
| --- | --- | --- |
| [App `ae0485d`][app-engine] | [`3c044f2` · v0.3.0][app-runtime] | This desktop uses Codex alone. Its [configuration][app-config] sets `tools: None`. It supplies workflow roots and registers no application tools. |
| [SWBPIPE `be1b3b0`][pipe-pin] | `chirality-engine-embedded` at [`9f2e390`][embedded] | The selected crate uses a [Codex-only transport][transport]. The [first-release requirements][pipe-first] call for all three harnesses. That support cannot be inferred from this dependency. |

Engine later [replaced the separate embedded crate][replacement] with
contained sessions built on the shared adapters. The core ports,
managed installation and Model Context Protocol (MCP) bridge belong to the
`99b36a5` design. Adopting them is a decision for each host.

### The host and the agent can each initiate an exchange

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

At App [`ae0485d`][app-basis] the team uses Library 3.11.0 for development.
The [desktop build][app-bundle] selects Library 4.0.0.
The default configuration gives Engine the bundled workflows directory.
A project can supply its own methods too.

App's [workflow choice test][app-choice] supplies two methods named
`estimate`, one in a project and one in a simulated bundle. The name is
part of the fixture. The test uses a simulated Engine and observes
App's outgoing requests. The Engine steps below follow the Rust source
at [`3c044f2`][app-engine]. The replay does not execute them.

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

The [4.0.0 edition of this account][earlier] followed an earlier App
revision that selected Library 3.8.0 for its bundle. The selection
changed in App. Publishing a Library edition alone leaves existing
applications on their chosen versions.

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
[A product's structure](../workflows/software-decomp/resources/product-structure.md)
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

### App and Scale as complementary scratchpads

A **scratchpad** gives someone room to try an idea, change the way they
are trying it and discard either. In App the person might develop an
instrument that lays the two studies over a schedule. In Scale the
participants could try different arrangements for checking overlaps.
Who can raise a conflict? Can they reach the person who can still change
the sequence? What happens when the usual coordinator is away?

The same distinction applies inside a specialist application. In
[App's layout example][layout], an engineer turns a sizing worksheet
into a program that draws equipment arrangements. Two units fit
because they share a maintenance corridor. Who will arrange for them to
take turns using it, and for how long? A change to the design has
created a continuing job. A planner could develop the means to estimate
that job inside EPC Project, independently of App.

The Library interprets [Scale's aim][practice] as a scratchpad for
organizations. A group could use App to make its first instrument for
experimenting with an organization. It could then try that organization
on the work of developing App. In the composition proposed here, Scale
would host agents through Engine. People in another host could also
participate from there if both applications supported the exchange.
Sharing Engine alone establishes no such connection.

Engine's [design paper on collective agency][scale] asks how an
observation can reach a decision in time. It recommends a
[small field inquiry][inquiry] before deciding which parts of the
exchange warrant [a shared capability][allocation].

## One possible composition

### What a change of date sets in motion

[Project Init][proposal] is a fictional engineering, procurement and
construction (EPC) proposal. The proposal team is the group using the
instruments in this example. **EPC Project** is the application concerned
with planning and estimating capital projects.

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

That question can change the instrument. Let the planner select any
promised report and ask **which part of it could change a decision in
time**. It can also change the organization. The checker might ask the
supplier directly for an earlier finding. Either proposal can be tried
independently. No live connection between the applications is assumed.

### Does the other participant see the same work?

Imagine changing Week 5 to Week 3 in a preview and asking an agent,
*Why did the finish move?* A reference to the correct cell can still
lead to the saved Week 5 value. The host could pass the preview explicitly,
save a separate case or explain which version the agent can inspect.

Switch to a case with the same finish date but a different crew. Let the
first reply arrive last. Can the lead tell which crew the explanation
concerns before making the offer? This is a proposed test for an
interaction that could serve several applications.
[Live interaction trials][live] · [Examining a composition](thesis/07_se_design_analysis.md#765-examining-a-composition)

## How the Program changes its own practice

### Who takes up a discovery?

The answer depends on where a distinction was lost. If a piping export
makes two solves indistinguishable, examine the exporter. If the
worksheet dropped a column, examine the worksheet. If several hosts
lose the target when a person switches views, the Engine team has a
reason to investigate a reusable interaction. A useful way to recognize
the mistake could become a Library exercise. Each owner decides what to
change and maintain.

A discovery can also grow into a new application. In [App's example][app-kernel]
a photographer puts two accounts of a picture side by side. A historian
develops that interaction into a way of preserving disagreement between
witnesses. The comparison becomes an **application kernel** when someone
grows a new practice and its instruments from it. The interaction could
survive a complete rewrite. The new application could embed Engine itself.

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

[layout]: https://github.com/sgttomas/chirality-app/blob/ae0485dc40a234b3c90f1e25e5715d6390a99c54/docs/PRD.md#how-much-space-should-we-leave
[app-kernel]: https://github.com/sgttomas/chirality-app/blob/ae0485dc40a234b3c90f1e25e5715d6390a99c54/docs/PRD.md#where-a-new-application-begins
[app-intent]: https://github.com/sgttomas/chirality-app/blob/ae0485dc40a234b3c90f1e25e5715d6390a99c54/docs/PRD.md#5-product-intentions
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
[standalone]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/docs/PRD.md#standalone-domain-applications
[open]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/crates/core/src/engine.rs#L323
[ports]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/crates/core/src/ports.rs#L82
[installs]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/crates/core/src/ports.rs#L236
[install-adapter]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/crates/install/src/port.rs#L24
[assembly]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/crates/engine/src/lib.rs#L115-L137
[substitution]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/crates/core/src/engine_neutral_tests.rs#L106-L130
[host-tools]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/docs/harnesses.md#application-tools
[handler]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/crates/core/src/api/app_tools.rs#L283
[engine-boundary]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/docs/PRD.md#interaction-and-control-in-other-applications
[contained]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/docs/PRD.md#contained-hosts
[live]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/docs/PRD.md#exp-02--what-changes-when-the-work-is-live
[exchange]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/docs/chirality-at-scale.md#07-what-crosses-the-boundary
[scale]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/docs/chirality-at-scale.md#02-what-grows-when-a-group-grows
[inquiry]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/docs/chirality-at-scale.md#22-commission-an-encounter-before-a-platform
[allocation]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/docs/chirality-at-scale.md#18-what-belongs-where
[pipe-scope]: https://github.com/sgttomas/SWBPIPE/blob/be1b3b06c3a910708e75cae9a4e10688c074a430/docs/PRD.md#swbpipe-and-other-applications
[pipe-case]: https://github.com/sgttomas/SWBPIPE/blob/be1b3b06c3a910708e75cae9a4e10688c074a430/docs/PRD.md#what-is-holding-the-line-in-place
[pipe-pin]: https://github.com/sgttomas/SWBPIPE/blob/be1b3b06c3a910708e75cae9a4e10688c074a430/apps/desktop/src-tauri/Cargo.toml#L22
[pipe-first]: https://github.com/sgttomas/SWBPIPE/blob/be1b3b06c3a910708e75cae9a4e10688c074a430/docs/PRD.md#L690-L697
[embedded]: https://github.com/sgttomas/chirality-engine/blob/9f2e3906628793b84bc79c06a1f4ad7e28ea328c/crates/embedded/src/lib.rs#L1-L3
[transport]: https://github.com/sgttomas/chirality-engine/blob/9f2e3906628793b84bc79c06a1f4ad7e28ea328c/crates/embedded/src/types.rs#L23-L26
[replacement]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/docs/embedding.md#L3-L11
[proposal]: https://chirality.ai/project-init
[practice]: https://chirality.ai/tools#practice
[earlier]: https://github.com/sgttomas/chirality-library/blob/7dc549a87776d7963b3c512811d9d033262d0db9/docs/SYSTEM_ARCHITECTURE.md#a-workflow-from-library-to-app-to-engine
[regression]: https://github.com/sgttomas/chirality-library/blob/7dc549a87776d7963b3c512811d9d033262d0db9/tools/validation/test_validate_setup_crosschecks.py#L724-L762
