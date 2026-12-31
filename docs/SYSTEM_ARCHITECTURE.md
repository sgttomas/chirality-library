---
name: chirality-program-system-architecture
description: How the projects of the Chirality Program form a whole that people and agents can discover from the work at hand.
metadata:
  kind: explanation
  surface: reference
---
# System architecture of the Chirality Program

**Chirality is a project in which people develop their capacity to
undertake projects.** Wherever a person brings an agent into the work,
they should be able to find their way from there into as much of the
whole as their purpose requires.

At the scale of the Program, the [projects](#the-surfaces-of-the-program)
are the points of entry. Each is an undertaking in its own right.
Each can also contribute something to another undertaking. Within a
project the same relationship recurs. A calculation may be the whole
subject of an engineer's attention this morning and one premise of
a much larger decision this afternoon.

Consider [an engineer who develops a way to draw a layout][layout] from
a sizing calculation. Seeing two units side by side, the engineer wonders
whether they could share a maintenance corridor. A planner knows how the crews
can work. Between them they can now explore a design possibility that
neither the calculation nor the schedule suggested on its own. The
question has given two previously separate pieces of work a relationship
and may change them both.

That is how the Program grows too. A practitioner can take a method
from the Library, develop a variation in App and discover through use
what the original author missed. A reader has become a contributor.
The Program can now learn something about its own methods that
neither maintaining a collection nor building a workspace could
establish in isolation.

**People give the work its shape. The work gives an agent a way to
discover that shape.** A useful agent can pursue a question across
the Program without maintaining a picture of everything in it.

[Whose capability is extended?](thesis/CHIRALITY_FRAMEWORK.md#whose-capability-is-extended)

## The surfaces of the Program

A **surface** is something a person and an agent can point to, examine
and change together. Where someone enters the Program depends on
what they are trying to do.

| Project | What someone can work on there |
| --- | --- |
| [Chirality Project](#what-has-each-application-selected) | How an organisation undertakes a job, from the proposal and execution plan through award, change and completion |
| [SWBPIPE][pipe-scope] | A piping design and the analytical model through which an engineer understands its behaviour |
| [Chirality App][app-intent] | The instruments practitioners make and the environment in which they work with agents |
| [Chirality Library](PRD.md) | Ways of understanding and doing work that another participant can take up, examine and adapt |
| [Reference Library](#who-takes-up-a-discovery) | Engineering information and the evidence for a reading of the original source |
| [Models R&D](#who-takes-up-a-discovery) | What a model can learn to do and how to tell whether it does it well |
| [Dispatch](#what-dispatch-inherits-from-engine) | Work one agent can entrust to another, and how to recover and continue that contribution |
| [Root][practice] | The Program's own practice, including how it discovers worthwhile work and learns from experience |
| [Fleet](#what-would-give-us-reason-to-redraw-a-boundary) | The computing environment in which the Program develops and the means of looking after it |

Fleet is independently governed. Its place here reflects the influence
of the working environment on what people conceive and build.
[T3 Code][t3] is an external project and the Program owner's preferred
environment for working with agents.

This is the [Library's account](PRD.md#lib-06--keep-the-contributions-distinct-and-usable-together).
The descriptions of private undertakings reflect the owner's direction
and clearance on 31 December 2026. The underlying material remains with
its custodians. Each project determines its own commitments, access,
implementation and adoption.

## How the components connect

### What an agent can discover locally

An agent arriving anywhere in this work should be able to learn what
it has in front of it, what it is for, what someone is relying on and
where to look next. A **locality** might be the estimate a person is
editing, the work of a discipline or an entire project seen from
another project. What counts as local depends on the question.

The [Framework's fractal property](thesis/CHIRALITY_FRAMEWORK.md#34-the-fractal-property)
concerns questions that recur at different scales. The architectural
idea we draw from it is that **discovery can recur too**. Follow a
relationship into another part of the work and the material there
should let the agent orient itself again. An agreement can do this
in a few sentences. A software project may need a guide, the current
design and a way to query the work.

The [thesis](thesis/04_architecture.md#435-the-four-structures) distinguishes
what belongs together in a **tree**, what depends on what in a **graph**
and what else bears on the question in a wider **network** of
relationships. **Attention** is how people and agents select and bring
together what matters. The graph makes a branch discoverable. The
person's steering, a skill or a workflow can give an agent a reason
to follow it. A new observation can give the person a reason to turn
elsewhere, even where nobody has yet made a connection explicit.

The practical test is to **start in the middle**. Give a new participant
a result and a question about it. Can they discover the relevant
context there, follow the relationships the answer depends on and
recognise when they have enough to act? How much did the person who
brought them in have to reconstruct for them?

### How much context is enough?

Suppose an estimator asks where a rate came from. The estimate names
the agreement used. The agreement gives the rate and its period of
application. That may settle the question.

*“Now price the delay, using the terms we agreed for this job.”*
The revised dates matter. If the work crosses the end of the agreement,
the estimator may need the person negotiating its renewal. A skill
could help the agent recognise the expiry. The team's usual workflow
could take it to the agreed way of pricing an extension. The estimator
can ask for a range today and leave the negotiation alone.

Enough context to **identify** the rate was insufficient to **apply**
it. A gap that could change the answer warrants further inquiry or a
qualification. A missing link in the documentation cannot establish
that nothing else matters. Conversely, finding a link gives the agent
no assignment to pursue it.

### The same discovery between projects

*“I can see Visual verification in the Library. Why can't I find it
in my copy of App?”*
Starting in App, the agent can follow its [edition selection][app-library]
to the [methods in that edition][selected-skills]. If the method was
introduced later, that explains its absence from the supplied collection.
The [comparison below](#what-has-each-application-selected) shows this
difference at a particular App revision.

Start instead in the Library. *“We corrected a method. Did the
correction reach the person who raised the problem?”* Now App's
selection is one place to look. The person's installed version and
any local copy they used matter too. The next useful evidence may
come from the person. An account of every Library consumer would
still leave their question unanswered.

In the Library's own [division of work](thesis/04_architecture.md#434-structural-and-dependency-views),
a team describes what it needs where it uses the contribution. A
[query](../tools/deliverables/README.md#locate-work-in-the-library)
can find the source of a need or trace who relies on it. The
[local work graph skill](../skills/construct-local-work-graph/SKILL.md)
helps an agent interpret those results when planning work. The App
example crosses projects by following an ordinary source reference.
Both give a participant a way to discover the relevant neighbourhood
from the work at hand.

## How a project takes shape

An organisation brings experience to a new undertaking. People have
ways of dividing work, deciding what counts as a good result and
recognising who can speak for it. Some of that practice is in a
procedure. Some becomes apparent only when someone explains why they
handled the last job as they did.

An agent can know quite a lot about engineering and still know very
little about this organisation. It can learn from a person, an earlier
estimate or a method the team uses. It can bring that experience to
a new job while leaving the shape of the job open. A project already
under way has a structure of its own to discover.

### A starting ontology

People undertake work **for a purpose**. Its **scope** gives the work
bounds. Within it people take responsibility for **contributions**
that someone can use. A contribution takes on meaning in relation to
that use. A planner may need a range to compare alternatives today and
a confirmed value to make an offer tomorrow. A need leaves open who,
if anyone, has made a **commitment** to meet it.

These distinctions give an agent a way into an unfamiliar project.
The people undertaking the work decide what belongs together, what
deserves to be distinguished and which relationships matter. An agent
can notice something unexpected and bring it to them while it can
still change the undertaking.

**Project documentation is where this learning can persist.** A
correction to the estimate belongs with the estimate. A ruling on how
the organisation prices extensions might change its estimating practice.
A working assumption for this offer can stay on this job. Those
differences matter to the next participant, who may have no memory
of the conversation.

<a id="what-should-chirality-build"></a>
<a id="what-would-a-developer-incorporate"></a>

### What deserves to be repeatable?

Return to the engineer and the layout. Once the calculation works,
the engineer wants to use it again without explaining it to an agent
and getting a slightly different calculation each time. The worksheet
can do the calculation. A skill can help someone recognise when to use
it, obtain the right inputs and examine a surprising result. A colleague
can use either independently.

A team can make a familiar operation dependable and leave the choice
of when and why to perform it with the practitioner. For example, a
tool can compare two revisions. The person might use the comparison
to correct a design, prepare a report or decide to leave an issued
document alone. The person's request, the team's practice and the
circumstances of the job give the operation its place in the work.

<a id="when-would-a-workflow-help-connect-workbooks"></a>
<a id="what-does-the-finished-instrument-need"></a>

Where the sequence itself recurs, people can keep it in a method or
choose to make part of it [executable](PRD.md#lib-16--choose-executable-coordination).
The [workbook example][earlier-workbooks] asks when a formula suffices
and when coordinating several operations across a wait would help.
The instrument can have a much longer life than the conversation in
which someone developed it.

## How independently developed work fits together

<a id="app-and-scale-as-complementary-scratchpads"></a>

### What can someone build in App?

In [App's example][layout], the engineer's sizing worksheet now draws
two processing units side by side. Each layout allows room to remove
equipment for maintenance. The engineer sees a possibility. Could the
units share that space?

For the first time in this inquiry, the maintenance schedule matters.
The planner might settle the question in conversation. Or the planner
and engineer might try arranging the work in the worksheet. They could
discover that keeping the corridor clear depends on an agreement
[nobody has undertaken to maintain][app-corridor].

<a id="designing-the-connection"></a>
<a id="what-would-establish-that-the-connection-works"></a>

**What does the connection mean?** If the crews only need the space
in turn, a comparison of bookings could be useful. If an inspector
needs continuous access, an empty calendar tells us very little. Try
two sites with identical bookings. A delivery obstructs one corridor
between bookings. Which site can the inspector get through?

The distinction came from someone understanding the use of the space.
Once made, it can change the drawing, the way the team plans work or
the questions an agent knows to raise on the next layout.

<a id="changing-the-working-environment-in-app"></a>
<a id="how-can-people-and-agents-work-on-the-same-thing"></a>

### When does a connection belong in the work?

If a planner makes a comparison once to explore an idea, it may have
served its purpose. If the team adopts a layout on the strength of the
comparison, someone revisiting that layout needs to find what it
assumed. A note on the drawing pointing to the access agreement could
be sufficient. If the team has to check every new booking against it,
the planner may want a reusable check.

The same applies to the Program. Two applications can exchange a
table for one job. A shared operation becomes worth considering when
someone has a continuing use for it and can explain what it must
preserve. The [two-restraint example][earlier-match] shows how a match
between a piping study and a scheduled activity can be wrong even
when both applications give correct answers.

<a id="what-crosses-a-boundary"></a>

## One possible composition

### What a change of date sets in motion

[Project Init][proposal] illustrates a fictional engineering, procurement
and construction proposal. Bringing some piping work forward moves
the forecast finish from Week 13.4 to Week 12. The price still fits.
The schedule now calls for confirmed suction conditions at the end
of Week 3 instead of Week 5. This earlier demonstration illustrates
a planning question. It establishes no implementation of Chirality Project.

**Can the lead offer Week 12?** If Week 3 expresses the piping team's
need, the lead has a question for the process engineers. If they have
agreed to supply confirmed conditions then, the lead has grounds to
count on their contribution within the terms of that agreement. Both
schedules can look identical. **A need commits nobody to supply it.**

<a id="what-warrants-attention-now"></a>
<a id="does-the-other-participant-see-the-same-work"></a>

Now suppose the process engineers can give a range in Week 3. The
piping lead can identify which studies could start with a range and
which would need repeating. The planner can price the additional
review. Whether that is worth doing depends on the opportunity the
team is pursuing. The useful discovery here is that the work can
be divided differently.

[Earlier development of the case][earlier-schedule] ·
[Examining a composition](thesis/07_se_design_analysis.md#765-examining-a-composition)

## How the Program changes its own practice

### Who takes up a discovery?

Suppose an agent quotes an engineering requirement from an earlier
edition. A person may spot the mistake because they know what changed.
Where should that discovery live so someone else can benefit?

If a table was assigned to the wrong edition, correct the reading
where it is maintained. If the agent had the right source and applied
the wrong rule for choosing an edition, someone may be able to improve
a method. If a model repeatedly fails with the right material and
instructions, there is a question worth taking to Models R&D.

These explanations would lead people to change different things. Give
the agent the relevant passage directly and see what happens. A
correction that settles this job may be all the person needs. A
claimed improvement in a model calls for an independent comparison on
work kept out of training. For research on its material, Reference
Library maintains the source evidence and the basis for that evaluation.
The application owner decides what to adopt.

### Did the improvement arrive?

A [Library experiment](thesis/08_implementation.md#857-an-experiment-with-the-means-of-examination)
found that a change of separator in a dependency declaration could
make a checker report no problems while examining no dependencies.
The team repaired the checker. Another separator exposed a further
limit. The question *what did the checker examine?* travelled further
than the repair.

Root can examine authorised experience across projects. Did the next
team notice a missing input while it could still change the work?
Could it have done so as easily with its earlier practice? A team can
share a cleared example with the Library while keeping its project
private. Root has no access to client repositories through that exchange.

### What would give us reason to redraw a boundary?

Fleet is a useful case. Suppose people on two machines independently
lose the ability to continue their work when a third machine restarts.
Knowing where each agent runs was insufficient. The person looking
after the machines has discovered a shared dependency. Recording it
where someone plans the next restart may solve the problem.

Now suppose a product team has come to rely on that arrangement.
Could someone elsewhere still use the product without those services?
Is there a good reason to require them? A condition of development
has become a question about the product. Fleet can explain the
dependency. The product team decides what belongs in the design.

There was no need to anticipate this relationship when either project
began. Once the team knows what it relies on, it can make that reliance
discoverable where the next person will encounter it. The Program
develops through changes like this, including changes to the very means
people use to [discover and examine their work](thesis/CHIRALITY_FRAMEWORK.md#6-the-axiom).

## What the evidence establishes

### What has each application selected?

[Chirality App at `43d2b9b`][app-current] supplies a custom frontend for
[T3 Code 0.1.18][app-upstream] and a standalone HTML workspace for
trying skills offline. Its [reader][app-catalog] checks the complete
[pinned Library 5.4.0][app-library] and reads 32 skills. The Library
added [Visual verification][later-skills] after that edition. This
comparison identifies build inputs. To answer a question about a
particular installation, check the build in use. To establish what
reached an agent, examine the actual exchange.

**Chirality Project** replaces EPC Project in the Program. It is planned
as the first product built on App. A team should be able to continue
working with its job in its own tools after closing Project and App.
[App's responsibilities][app-responsibilities] leave the meaning of the
work and the effects of operations with the application that owns it.

**SWBPIPE.** The owner's design retains direct engineering work in
SWBPIPE. A local operator should work alongside the model without T3
installed. T3 Code is central to the broader work with hosted agents,
including their conversations and coordination. Changes to the
engineering work go through SWBPIPE so it can account for their effects.

The [published supplier constraint][pipe-supplier] and [assistant
requirements][pipe-assistant] at `40e6e03` still name Engine and
reserve file operations for the person. The SWBPIPE owner decides how
to reconcile those terms with the new direction. App's frontend and
T3's provider catalogue alone establish no working SWBPIPE integration.

<a id="where-should-an-agent-work"></a>
<a id="who-acts-and-who-answers-for-the-result"></a>

### Where does an agent's action take effect?

An engineer changes a restraint while an agent is investigating it.
A [provider handoff][t3-handoff] can carry earlier messages to a new
provider. A [move between machines][t3-move] can also carry workspace
files. A separate worker can receive just a brief. The engineer has
reason to ask both what the recipient may see and which revision the
recipient is looking at. Even a complete transcript could miss the
engineer's change.

[T3's server][t3-architecture] manages conversations and provider
processes. A [custom frontend][t3-frontend] runs with desktop
permissions. Hiding a command cannot restrict what an agent can reach
through other routes. The [earlier account of working environments][earlier-environment]
distinguishes isolation from what can be recovered after a mistake.

Try [SWBPIPE's interruption case][pipe-stop]. Stop a request just
before an edit takes effect, then in a separate trial just after it
takes effect but before the reply arrives. Can the engineer see which
edit took effect, undo it without losing a separate change and rely on
late calls being refused? Check the open work before retrying. A
conversation checkpoint alone cannot settle what happened.

<a id="where-would-an-agent-plane-run"></a>
<a id="who-looks-after-outstanding-work"></a>

### What Dispatch inherits from Engine

[Engine's assignment design][engine-assignment] let one thread entrust
work to another. Dispatch takes up the question of how a caller can
entrust a bounded task to an independent worker and recover the
contribution. Its proof uses no Engine code.

In a private demonstration reported here with the owner's permission,
a T3 caller assigned a fixed synthetic register check to a local Pi
worker. The exercise showed that a caller could recover the same job
and its verified counts after reconnecting. It also covered cancellation.
The check had a known answer. Inspecting a worker's full answer and
continuing its thread on an open-ended assignment remain proposals.
A worker can run locally while the caller uses a hosted provider.
Where the answer goes matters as much as where the worker runs.

<a id="a-possible-design-for-scale"></a>

## How the architecture changed

The Library's [4.1.0 account][two-cores] proposed independent Engine and
Scale cores. The [owner ended that direction][scale-decision].
[Engine closed on 20 December 2026][engine-closeout]. Its last published
milestone was v0.5.0. The final development implementation at `efd6394`
included unreleased work and did not receive full release qualification.
Existing applications can keep their selections. Neither project has
a continuing obligation to supply the Program.

The [preceding account][earlier-design] named EPC Project and left
T3 Code optional for SWBPIPE. The present account follows the owner's
subsequent decisions about Project and the two kinds of assistant.
The Library can revise its explanation. Each participant retains
authority over its own work.

<a id="how-interaction-works-in-software"></a>
<a id="how-existing-applications-used-engine"></a>
<a id="ports-and-adapters-inside-engine"></a>
<a id="which-version-does-a-host-use"></a>
<a id="the-host-and-the-agent-can-each-initiate-an-exchange"></a>

### A workflow from Library to App to Engine

The [earlier implementation account][earlier-engine] preserves the
version comparisons, diagrams, host responsibilities and limits of
that evidence. The [thesis](thesis/04_architecture.md#which-part-supplies-which-capability)
examines the allocation at its own historical basis.

An earlier App example shows why a person might follow one connection
quite closely. [App at `ae0485d`][app-basis] selected Library 3.11.0
for development, [Library 4.0.0][app-bundle] for the desktop and
[Engine v0.3.0][app-engine]. At that time a Library *workflow* was
a readable method. A [T3 Code Workflow][t3-workbooks] is a program.

In [App's test][app-choice] two methods have the same name. The
[replay][app-test] uses a simulated Engine. Preview sent no turn.
The outgoing request carried the chosen path in both list orders.
The pinned Engine source [reads the method][workflow-read], [checks
it at thread start][thread] and [reads it again][turn] to [prepare
the turn input][mapping]. A file replaced between preview and send
could change the input while the path stayed the same. The replay
cannot tell us what a live provider received.

[T3 Tools, Inc.][t3-policy] publishes [T3 Code][t3] under the
[MIT licence][t3-license]. [Chirality App][app-notice] is an independent,
unofficial project. T3 Tools, Inc. is not affiliated with Chirality App
and does not endorse or maintain it.

[pipe-scope]: https://github.com/sgttomas/SWBPIPE/blob/40e6e03a9c4020eff41e9f675113deb42d827d4f/docs/PRD.md#swbpipe-and-other-applications
[app-intent]: https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/docs/PRD.md#5-product-intentions
[practice]: https://chirality.ai/tools#practice
[t3]: https://github.com/pingdotgg/t3code
[app-library]: https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/methods/library.json
[selected-skills]: https://github.com/sgttomas/chirality-library/blob/f07ba047d05c061531b3fb4cf20a43d592a39fdc/skills/README.md#choose-a-method
[earlier-workbooks]: https://github.com/sgttomas/chirality-library/blob/91ecb08119ae2d12d7ed95b9599e0e5dec1b76b2/docs/SYSTEM_ARCHITECTURE.md#when-would-a-workflow-help-connect-workbooks
[layout]: https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/docs/PRD.md#how-much-space-should-we-leave
[app-corridor]: https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/docs/PRD.md#what-did-we-count-on-when-we-kept-one-corridor
[earlier-match]: https://github.com/sgttomas/chirality-library/blob/91ecb08119ae2d12d7ed95b9599e0e5dec1b76b2/docs/SYSTEM_ARCHITECTURE.md#designing-the-connection
[proposal]: https://chirality.ai/project-init
[earlier-schedule]: https://github.com/sgttomas/chirality-library/blob/91ecb08119ae2d12d7ed95b9599e0e5dec1b76b2/docs/SYSTEM_ARCHITECTURE.md#one-possible-composition
[app-current]: https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/README.md
[app-upstream]: https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/frontend/upstream.json
[app-catalog]: https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/methods/catalog.mjs
[later-skills]: https://github.com/sgttomas/chirality-library/blob/91ecb08119ae2d12d7ed95b9599e0e5dec1b76b2/skills/README.md
[app-responsibilities]: https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/docs/PRD.md#3-the-apps-responsibilities
[pipe-supplier]: https://github.com/sgttomas/SWBPIPE/blob/40e6e03a9c4020eff41e9f675113deb42d827d4f/docs/PRD.md#L891-L897
[pipe-assistant]: https://github.com/sgttomas/SWBPIPE/blob/40e6e03a9c4020eff41e9f675113deb42d827d4f/docs/PRD.md#L702-L742
[t3-handoff]: https://github.com/pingdotgg/t3code/blob/54edf6af83e72fefa86c2977afdd762b9075101c/docs/user/portable-handoffs.md#L3-L12
[t3-move]: https://github.com/pingdotgg/t3code/blob/54edf6af83e72fefa86c2977afdd762b9075101c/docs/user/remote-access.md#L119-L131
[t3-architecture]: https://github.com/pingdotgg/t3code/blob/54edf6af83e72fefa86c2977afdd762b9075101c/docs/internals/01_architecture.md
[t3-frontend]: https://github.com/pingdotgg/t3code/blob/54edf6af83e72fefa86c2977afdd762b9075101c/docs/user/custom-frontends.md
[earlier-environment]: https://github.com/sgttomas/chirality-library/blob/91ecb08119ae2d12d7ed95b9599e0e5dec1b76b2/docs/SYSTEM_ARCHITECTURE.md#where-should-an-agent-work
[pipe-stop]: https://github.com/sgttomas/SWBPIPE/blob/40e6e03a9c4020eff41e9f675113deb42d827d4f/docs/PRD.md#L1155-L1172
[engine-assignment]: https://github.com/sgttomas/chirality-engine/blob/efd6394fd635c42fb872b397fe4e1569c794a60e/docs/assignment.md
[two-cores]: https://github.com/sgttomas/chirality-library/blob/3d7f6794cc0c180bff71706fe55ca86e71c3edaa/docs/SYSTEM_ARCHITECTURE.md#a-possible-design-for-scale
[scale-decision]: https://github.com/sgttomas/chirality-library/pull/95
[engine-closeout]: https://github.com/sgttomas/chirality-engine/blob/c1ec19b7f59ef264c0c97d75c8042aa5941bf7e5/CLOSEOUT.md
[earlier-design]: https://github.com/sgttomas/chirality-library/blob/91ecb08119ae2d12d7ed95b9599e0e5dec1b76b2/docs/SYSTEM_ARCHITECTURE.md#how-the-components-connect
[app-basis]: https://github.com/sgttomas/chirality-app/blob/ae0485dc40a234b3c90f1e25e5715d6390a99c54/AGENTS.md#library-source-for-the-work
[app-bundle]: https://github.com/sgttomas/chirality-app/blob/ae0485dc40a234b3c90f1e25e5715d6390a99c54/apps/desktop/library.json
[app-engine]: https://github.com/sgttomas/chirality-app/blob/ae0485dc40a234b3c90f1e25e5715d6390a99c54/apps/desktop/src-tauri/Cargo.toml#L19
[t3-workbooks]: https://github.com/pingdotgg/t3code/blob/54edf6af83e72fefa86c2977afdd762b9075101c/docs/user/workflows.md
[app-choice]: https://github.com/sgttomas/chirality-app/blob/ae0485dc40a234b3c90f1e25e5715d6390a99c54/apps/desktop/src/workflow-choice.test.tsx#L43-L101
[app-test]: https://github.com/sgttomas/chirality-app/blob/ae0485dc40a234b3c90f1e25e5715d6390a99c54/apps/desktop/README.md#check-a-workflow-choice
[workflow-read]: https://github.com/sgttomas/chirality-engine/blob/3c044f2bf11b642311bef577eda82c4abae3b5a7/crates/engine/src/workflows.rs#L66-L81
[thread]: https://github.com/sgttomas/chirality-engine/blob/3c044f2bf11b642311bef577eda82c4abae3b5a7/crates/engine/src/threads.rs#L169-L192
[turn]: https://github.com/sgttomas/chirality-engine/blob/3c044f2bf11b642311bef577eda82c4abae3b5a7/crates/engine/src/turns.rs#L157
[mapping]: https://github.com/sgttomas/chirality-engine/blob/3c044f2bf11b642311bef577eda82c4abae3b5a7/crates/engine/src/mapping.rs#L30
[earlier-engine]: https://github.com/sgttomas/chirality-library/blob/91ecb08119ae2d12d7ed95b9599e0e5dec1b76b2/docs/SYSTEM_ARCHITECTURE.md#how-existing-applications-used-engine
[t3-policy]: https://github.com/pingdotgg/t3code/blob/e951d0e8a5d864082c8deca6ad2bce1c3992a860/TRADEMARK.md
[t3-license]: https://github.com/pingdotgg/t3code/blob/e951d0e8a5d864082c8deca6ad2bce1c3992a860/LICENSE
[app-notice]: https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/THIRD_PARTY_NOTICES.md#t3-code
