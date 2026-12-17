---
name: chirality-program-system-architecture
description: How applications use Engine for agent interaction, how the Library proposes using Scale for systems integration, and who answers for the result.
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

**The central design question is what people and agents can do together
when we connect capabilities they already have.** A piping engineer
can identify the supports that two separate studies rely on. A planner
can tell when each support will be out of service. Bring those answers
together and they can spot a condition neither study examined.

**The Library proposes an architecture with two independent cores.**
Each addresses a different problem for an application developer.

- [Chirality Engine](#how-interaction-works-in-software) lets an application
  direct an agent and an agent invoke operations the application offers.
  A developer can embed its [Rust library][standalone] today.
- For [Chirality at Scale](#a-possible-design-for-scale), the Library
  proposes a small, independently embeddable core, ports, tools and
  documentation for systems integration. A developer could use it to
  connect calculations, applications and reports, exercise the connections
  and examine what actually ran. The [public guide][practice] describes
  Scale as private and in early development.

An application could embed **Engine, Scale, both or neither**. The engineer
designs the system and supplies its rules. [Chirality App](#what-can-someone-build-in-app)
aims to help people develop instruments and applications. Following
[App's design direction][app-author], a developer could use App to build
either core or the software that uses it. That choice alone gives the
finished program no dependency on App. Each owner decides what to adopt.

## How the components connect

A **host** is a program that incorporates a core. An **Engine host**
chooses which agent runtimes, or **harnesses**, it offers and which of
its operations agents can invoke. A **Scale host** could run a comparison
directly, without an agent, a harness or a user interface.

```mermaid
flowchart TB
    subgraph Hosts["Application responsibilities in one or more programs"]
        App["Chirality App<br/>Instruments"]
        EPC["EPC Project<br/>Project Init demonstration"]
        Pipe["SWBPIPE<br/>Piping systems"]
        Other["Another application<br/>Illustrative design"]
    end
    App ---|Source| Engine
    EPC ---|Public guide| Engine
    Pipe ---|Source| Engine
    Other -.-|Optional| Engine
    Other -.-|Optional| Scale
    Engine{{"Chirality Engine<br/>Agent interaction"}}
    Scale{{"Chirality at Scale<br/>Systems integration<br/>Library proposal"}}
    Engine --- Codex["Codex"]
    Engine --- Claude["Claude Code"]
    Engine --- Anti["Antigravity"]
    Library["Library"] <-->|Methods and examples| Hosts
    Root["Root"] <-->|Evidence and findings| Hosts
```

**The rectangles inside the group represent applications.** The two
hexagons represent cores an application could incorporate. The dotted
lines show independent choices. The [piping comparison](#what-would-a-developer-incorporate)
illustrates all four combinations. Neither core requires the other in
this design.

**Each Engine host chooses its own revision and parts.** Two applications
on the same machine can run different versions. A [new host][standalone]
can run an agent with Engine and a supported harness, independently of
App, Library, Root and Scale. No central Engine service is required.
The three harnesses below Engine show the choices in its design.
[Which ones a host offers](#which-version-does-a-host-use) depends on
the version and configuration it selects.

The labels distinguish source evidence, the public account and design options.

- **Source.** The [App configuration][app-host] and [SWBPIPE dependency][pipe-pin]
  identify integrations we can inspect in public code.
- **Public guide.** The [Program guide](https://chirality.ai/tools#engine)
  places [Project Init][proposal], the EPC demonstration, over Engine.
  In this account **EPC Project** names the planning application.
  Neither public page gives a source revision for that application
  or identifies the version of Engine it uses.
- **Optional.** The Library illustrates what a developer could choose.
  The diagram makes no claim that an application already embeds Scale.

The arrows illustrate **what people can exchange across projects**. A team
can take up a Library method, find an exception and offer the case back.
Root can examine an authorized example and bring a finding to the project
that can act on it. The teams developing Engine, Scale, Library and
Root can also participate. These
exchanges require neither a shared database nor automatic reporting
by any application.

The [Library maintains this account](PRD.md#lib-06--keep-the-contributions-distinct-and-usable-together).
Each project decides what it undertakes, permits and releases. SWBPIPE's
[requirements][pipe-scope] describe a rebuild. App's wider scratchpad is a
[design direction][app-intent]. The [public guide][practice] describes
Root as an active internal practice. The
[proposal for Scale](#a-possible-design-for-scale) goes beyond what
the guide establishes.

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
[Engine's principles for extending the product][replace]
give a practical test. Can the recipient still establish what was
examined, what could change and what can be recovered after failure?

## The surfaces of the Program

A **surface** is something a participant can point to, examine and change.
It might be a pipe support, a way to compare results or an agreement
about who will check them. A component's identity comes from what people
can work on there and which distinctions they can rely on it to preserve.

| Component | What people and agents develop | A question it helps them ask |
| --- | --- | --- |
| [App][app-intent] | A general-purpose scratchpad for developing instruments and new applications. Workflow is the first instrument. | Could we turn the comparison we just made into a control we can use again? |
| [Engine][engine-intent] | Reusable ways for people and agents to interact over work in an application. | Can an agent act on the item the person indicated and show what took effect? |
| [Scale][practice] | The [Library's proposal](#a-possible-design-for-scale) for a systems integration core and tools for application developers. | Did the report use the calculation and inputs the engineer intended? |
| [EPC Project][proposal] | A capital project and the means to engineer it, including its scope, estimate, resources and schedule. | Which assumption about engineering work makes this completion date possible? |
| [SWBPIPE][pipe-scope] | A piping design, its analytical model and the means to evaluate it. | Which support, load case and model state does this force belong to? |
| [Library](PRD.md) | Understanding expressed in roles, methods, checks, examples, teaching materials and the Program's account of itself. | Can another team use the method, recognize a limit and teach us something we missed? |
| [Root][practice] | Chirality's capacity to choose undertakings, carry them out and learn from their consequences. | Who actually used the change and what could they do differently as a result? |

### Who acts and who answers for the result?

Each application owns the meaning of its objects and the effects it will
permit. Engine can carry a request to change a support. SWBPIPE defines a valid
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

Engine is a [Rust library][engine-intent]. An Engine host can use its typed API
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

The following selections concern Engine. Each host decides which parts to use.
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
attention][engine-attention] in Engine's [direction toward v1.0][engine-direction].
The bridge alone gives a host no such guarantee.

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
[development build at `cfa47e5`][app-new-bundle] selects Library 4.0.1.
App chooses when to update. Publishing a Library edition alone leaves
existing applications on their chosen versions.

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
[SWBPIPE's design][pipe-exchange] leaves export with the engineer and
places any trial of a live exchange outside its contained assistant session.

Where a remote application already offers an appropriate API, an Engine
host's tool handler could call it. For a supported standard session, the host
can also configure its own [external MCP server][external]. The harness
calls that server directly. The application must enforce access and
revocation there. Contained sessions exclude that route.
A desktop with no such interface would need a way to expose the work
in its running instance before a remote caller could inspect unsaved
edits. An export alone still describes the state at export.

<a id="app-and-scale-as-complementary-scratchpads"></a>

### What can someone build in App?

A [**scratchpad**](thesis/glossary.md#current-conceptual-and-operational-terms)
gives someone room to develop a tool while trying it on the question
at hand. App asks what instruments people can invent as they discover
what they want to do. Its [design intentions][app-roles] include
questioning who is expected to do a job and trying a different division
of work.

In [App's layout example][layout], an engineer makes a sizing worksheet
draw equipment arrangements. Could two units share a maintenance
corridor if the crews take turns? A planner could compare bookings in
EPC Project or in the worksheet. As [App's example points out][app-corridor],
the layout can depend on an agreement nobody has undertaken to maintain.

**Now suppose inspectors need continuous access.** Two sites have
identical bookings. At one site a delivery blocks the
corridor between bookings. The comparison still answers whether the
bookings overlap. Neither schedule tells the planner whether inspectors
can get through. Someone must supply another observation or leave
that question open.

The engineer could use App to develop a comparison between the bookings
and an inspection record. The comparison could become a formula in the
workbook or a program the team maintains separately. The Library proposes
three tests, one for the authoring environment and one for each core
the developer might use.

| Question | What would expose a limit? |
| --- | --- |
| App · Can the planner develop the instrument? | The planner can edit bookings but cannot devise a way to show gaps in observed access alongside them. |
| Engine · Would the [proposed interaction][engine-boundary] preserve the selection? | The planning application identifies the site and the host identifies the conversation. With a different harness, the exchange silently loses the site reference. |
| [Scale as proposed by the Library](#a-possible-design-for-scale) · Could a developer examine the connection? | The comparison uses the wrong site's inspection. The developer can see that the dates agree but cannot tell which records were used. |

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

### A possible design for Scale

**The Library proposes Scale as Engine's peer for systems integration.**
The [public guide][practice] describes testing ways for people and agents
to organize work. The [Library's 4.0.2 account][scale-earlier] placed
Scale among the applications on that reading. The guide does not establish
adoption or release of the proposed core.
Scale's owner decides what to implement, release or operate.

**Why draw the boundary here?** In the [corridor case](#what-can-someone-build-in-app),
the team can change who warns the planner without changing any software.
The developer can also fix the site match without changing anyone's job.
The same integration problem arises when a single engineer combines
studies and a schedule in a report. That gives us a reason to test a
core independently of any application for organizing work.

[LIB-06](PRD.md#lib-06--keep-the-contributions-distinct-and-usable-together)
describes Scale's role in trying working arrangements. The Library can
still supply methods for distinguishing a dependency from a commitment.
This proposal asks a broader question. What integration work could
developers reuse across applications with different purposes? The
Library can revise its account. Changing its commitments is a decision
for its owner.

**Inside Scale**, a [hexagonal architecture][hexagonal] would keep the
core independent of particular providers. The core defines the ports it
needs. Adapters could obtain a selected observation from a file or from
a permitted query. The aim is to let an application use the core without
taking on an editor, an agent harness or a shared service. The host can
have its own architecture.

**In an application**, the developer could use Scale to construct,
exercise or examine connections among independently developed parts.
Each source defines its own objects and operations. The engineer designs
how the parts correspond, when a result can be used and which substitutions
are acceptable. The host implements those policies and supplies the
operations and permitted inputs. Each owner still controls what its
application will do.

For each supported operation, Scale would need to document what the
caller supplies, what the operation does and what the caller can
establish from the result. A developer could try a connection before
knowing what answer to expect. Conversely, a tool for examining a
calculation could work from evidence of a run made entirely outside Scale.
No particular runtime, model format, execution policy or provider
is assumed.

#### What would a developer incorporate?

Return to the [two piping studies](#designing-the-connection). Under
the [Library's proposal for Scale](#a-possible-design-for-scale), a
developer could build the planner's comparison four ways.

| Cores in the program | How it could work |
| --- | --- |
| Neither | A workbook compares two exports with ordinary formulas. |
| Engine only | The program offers its existing comparison to an agent through a [tool handler][handler]. |
| Scale only | A program with no user interface uses Scale to connect the studies to a schedule and produce a report. It needs no agent. |
| Both | The application uses Scale for the comparison and Engine to let an agent request it. The application checks the request and decides what the agent may see. |

**Building and running are separate choices.** A developer could
write the connections in code or use a dedicated system builder.
Under [App's design intentions][app-author], someone could develop
the builder itself in App. It might use Scale to check a design
and generate a standalone program that runs without Scale. It could
also run the design itself. The builder and its output each have the
four choices above. A builder could fix the connections when generating
code. A handwritten program could let a user substitute a supplier
while it runs.

**Calling a service is another choice.** The [comparison service](#designing-the-connection)
could embed Scale. Its clients could call it without incorporating
either core. A client might receive only the report, with no right to
inspect the underlying files or run the comparison again. A rule tried
by the developer, one activated by the operator and one that answered a
particular request can differ.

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
The engineer can check the match against the work orders. Under the
[Library's proposal for Scale](#a-possible-design-for-scale), a tool
could compare the activity and restraint identifiers observed during
the calculation with the pairs the engineer expected.
If the program reads a replacement schedule under yesterday's filename,
the builder's earlier check cannot establish what ran today. A result
made available to the report generator may never have been used.
Leave an unobserved step open.

The practical test for Scale is whether developers spend less effort
deciding what a change affects and verifying that calculations,
applications and reports still agree with the design. Count the cost
of maintaining the connections and checks, and look for errors that
escape them. Compare with ordinary code and the
[tools already available](#who-takes-up-a-discovery).

Engine's design paper [*Chirality at scale*][scale], subtitled
*A medium for collective human agency*, asks how an observation can
reach a decision in time. It recommends a
[small field inquiry][inquiry] before deciding which parts of the
exchange warrant [a shared capability][allocation].

### Where would an agent plane run?

We use **agent plane** here for the working arrangement through which
people and agents can initiate, redirect and return work, with someone
answerable for what remains outstanding. The Library proposes trying
an arrangement assembled from tools the participants already use.
The [host versions examined here](#which-version-does-a-host-use)
give us no evidence of the following exchange between machines.

Suppose a planner and a checker agree to use an existing file service
to exchange a request, a permitted schedule extract and a reply. Once
the checker accepts the request and has the inputs, the planner could
close the desktop application. The checker's host could embed Engine
to let an agent inspect the extract. The checker would return a proposal
identifying the version examined or report a problem. On reopening,
the planner could compare the proposal with the current schedule.
The planning application controls any change to it.

If the checker's host stops, a message between threads that is still
[waiting in Engine's memory][engine-delivery] is lost. The file service
could retain the request and any reply saved there. If the reply is
missing, the planner still needs to find out how far the check got.
Redirecting future requests leaves the earlier one with the original
checker. To transfer that job, the parties would have to agree on what
remains to do, who takes it on and who may see the extract.

The participants decide who may check the extract. An application
could use [the Scale core proposed by the Library](#a-possible-design-for-scale)
to connect the selected check to the planner's work and Engine to
involve an agent. A dedicated service would need a further
reason, such as several clients needing to continue the same live session,
and an operator willing to support it. A standalone network service
falls outside [Engine's stated scope][engine-scope].

## One possible composition

### What a change of date sets in motion

[Project Init][proposal] demonstrates planning and estimating for a
fictional engineering, procurement and construction (EPC) proposal,
Northbank Water Transfer. The proposal team uses the instruments.
**EPC Project** is the name used here for the planning application.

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

Here a query alone might suffice. To connect the check to other work,
a developer could use [the Scale core proposed by the Library](#a-possible-design-for-scale).
The engineer decides which uses deserve attention and what evidence
would settle each. The application can apply that rule.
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
[engine-direction]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/docs/PRD.md#L3-L6
[engine-attention]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/docs/PRD.md#L233-L239
[engine-delivery]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/docs/assignment.md#L108-L123
[engine-scope]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/docs/PRD.md#7-non-goals
[contained]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/docs/PRD.md#contained-hosts
[live]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/docs/PRD.md#exp-02--what-changes-when-the-work-is-live
[exchange]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/docs/chirality-at-scale.md#07-what-crosses-the-boundary
[scale]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/docs/chirality-at-scale.md#02-what-grows-when-a-group-grows
[inquiry]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/docs/chirality-at-scale.md#22-commission-an-encounter-before-a-platform
[allocation]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/docs/chirality-at-scale.md#18-what-belongs-where
[pipe-scope]: https://github.com/sgttomas/SWBPIPE/blob/42e0bd9970aa6f8a10626aef10148bbedf56371f/docs/PRD.md#swbpipe-and-other-applications
[pipe-case]: https://github.com/sgttomas/SWBPIPE/blob/42e0bd9970aa6f8a10626aef10148bbedf56371f/docs/PRD.md#what-is-holding-the-line-in-place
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
[replace]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/docs/PRD.md#principles-for-extending-engine
[app-host]: https://github.com/sgttomas/chirality-app/blob/cfa47e5d7c2bce7be2ee712fed944e1420371d35/apps/desktop/src-tauri/src/lib.rs#L41-L75
[app-new-pin]: https://github.com/sgttomas/chirality-app/blob/cfa47e5d7c2bce7be2ee712fed944e1420371d35/apps/desktop/src-tauri/Cargo.toml#L19
[app-new-engine]: https://github.com/sgttomas/chirality-engine/blob/c453129dd3ef078bbe10ebc1a93c69133d566558/crates/engine/src/lib.rs#L125-L138
[app-new-guide]: https://github.com/sgttomas/chirality-app/blob/cfa47e5d7c2bce7be2ee712fed944e1420371d35/apps/desktop/README.md#L23-L29
[app-new-bundle]: https://github.com/sgttomas/chirality-app/blob/cfa47e5d7c2bce7be2ee712fed944e1420371d35/apps/desktop/library.json
[app-transfer]: https://github.com/sgttomas/chirality-app/blob/cfa47e5d7c2bce7be2ee712fed944e1420371d35/docs/PRD.md#L404-L416
[app-author]: https://github.com/sgttomas/chirality-app/blob/cfa47e5d7c2bce7be2ee712fed944e1420371d35/docs/PRD.md#L378-L402
[app-roles]: https://github.com/sgttomas/chirality-app/blob/cfa47e5d7c2bce7be2ee712fed944e1420371d35/docs/PRD.md#L441-L455
[app-corridor]: https://github.com/sgttomas/chirality-app/blob/cfa47e5d7c2bce7be2ee712fed944e1420371d35/docs/PRD.md#L112-L148
[app-compare]: https://github.com/sgttomas/chirality-app/blob/cfa47e5d7c2bce7be2ee712fed944e1420371d35/docs/PRD.md#L760-L780
[pipe-exchange]: https://github.com/sgttomas/SWBPIPE/blob/42e0bd9970aa6f8a10626aef10148bbedf56371f/docs/PRD.md#L1000-L1024
[external]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/docs/harnesses.md#L115-L129
[listen]: https://www.postgresql.org/docs/17/sql-listen.html
[discover]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/docs/chirality-at-scale.md#12-spend-intelligence-where-it-changes-the-decision
[sources]: https://github.com/sgttomas/chirality-engine/blob/99b36a5f4012bb3657a555ba8ccd41e7d089c0ad/docs/chirality-at-scale.md#08-let-the-sources-stay-different
[app-release]: https://github.com/sgttomas/chirality-app/blob/2560a6c6ebcb9596730c335125439587a71478ea/apps/desktop/README.md#L8-L21
[app-release-bundle]: https://github.com/sgttomas/chirality-app/blob/2560a6c6ebcb9596730c335125439587a71478ea/apps/desktop/library.json
[app-release-pin]: https://github.com/sgttomas/chirality-app/blob/2560a6c6ebcb9596730c335125439587a71478ea/apps/desktop/src-tauri/Cargo.toml#L19
