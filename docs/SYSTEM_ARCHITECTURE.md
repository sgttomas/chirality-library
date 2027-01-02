---
name: chirality-program-system-architecture
description: How people organise distributed teams of agents, extend their capabilities through applications and develop the means of doing professional work.
metadata:
  kind: explanation
  surface: reference
---
# System architecture of the Chirality Program

**Chirality is a project in which people develop their capacity to
undertake projects.**

People put the thesis and Framework into practice when they **organise
and direct a distributed team of agents**. Applications extend that
capability into the work of preparing a bid, designing a plant or
building a new instrument. In doing one job people can discover a
better way to do the next, or a possibility they had yet to imagine.

[![The thesis informs the Framework. People put it into practice by directing distributed agent work. Applications extend what the team can do, drawing on methods, open-source tools, evidence and models across domains. Root learns across the Program. Fleet supports development.](system-architecture.svg)](system-architecture.svg)

The diagram shows the Program's design. Read down from the ideas to
their expression in practice, or come in through any project and
follow the relationships that matter to the work at hand.

## From the thesis to action

The [thesis](thesis/README.md#research-question) asks what turns the
capability of agents into purposeful, accountable work and how doing
that work can improve the means available to the next team. The
[Framework](thesis/CHIRALITY_FRAMEWORK.md#1-purpose) gives people a
way to examine what they are working on, the grounds for what they
believe, how they can act and what matters to whom.

Those questions inform how people divide an undertaking. What should
one agent be able to see together? What might another discover by
working independently? Who will bring their contributions together,
and can the person responsible still change direction?

**The organisation of the team is itself an engineering decision.**
Giving an agent a different method, a different body of evidence or
a different part of the problem can change what the team is able to
recognise. The person directing the work decides what to entrust to
others and [what to stand behind](thesis/CHIRALITY_FRAMEWORK.md#25-agency-delegation-and-accountability).

### Where Dispatch fits

[**T3 Code**][t3] is the chosen environment for coordinating agents,
particularly for working with frontier models at scale. **Dispatch**
gives an organisation a way to put its own local models to work on
its own terms. [**Pi**][pi] is the chosen agent harness for that work.

In the design shown, a coordinating agent in T3 gives an assignment
through Dispatch to an independent Pi worker. The project can choose
the worker's model, brief, tools and sources for that contribution.
Dispatch manages the assignment and shared capacity so the caller can
inspect, redirect and recover the work across conversations. The
caller remains responsible for integrating the contribution.

The coordinating agent can itself run in Pi. Even with the same model
on both sides, one agent can keep the larger question in view while
another works in depth with just the material it needs. T3 Code also
supports [delegation of its own][delegation]. An application can work
with Pi directly. The choice of how to organise work is distinct from
the choice of model.

## The surfaces of the Program

A surface is something a person and an agent can point to, examine and
change together. The applications extend what a team can do by giving
it the means to work directly on a particular subject.

### What can someone build in App?

[**Chirality App**][app-purpose] lets practitioners develop instruments
and the environment in which they work. Its frontend builds on
[T3 Code][app-responsibilities]. In [one example][layout], an engineer
and an agent make a sizing worksheet draw the equipment arrangement.
The engineer can now try a different capacity directly.
Seeing two units side by side suggests a new possibility. Could the
crews share the space needed for maintenance?

That question gives the layout and the maintenance schedule a relationship.
The engineer and planner might settle it in conversation. If the design
relies on an [agreement to stagger the work][corridor], a colleague
returning to the drawing needs a way to find that agreement. If the
question keeps arising, the team may develop a reusable comparison.
The engineer set out to size equipment and ended up with a way for
two disciplines to explore a design together.

### Developing a practice through its use

**Chirality Project** extends this capacity into project delivery.
An organisation can develop its way of estimating, scheduling and
controlling work while taking a job from proposal through award, change
and completion. Project is planned as the first product built on App.
The team should be able to continue working in its own tools after
closing both.

[**SWBPIPE**][pipe] illustrates what a domain application adds. An
engineer can work on a piping system and the analytical model used to
understand its behaviour. The design calls for direct work, a local
operator independent of T3 and T3 Code as the centre for coordinating
hosted agents. In each case changes go through SWBPIPE so it can account
for their effects. The engineer judges whether the model represents the
plant adequately.

### What the team can draw on across domains

| Project | Contribution | What the practitioner can change |
| --- | --- | --- |
| [Chirality Library](PRD.md) | Reusable methods, skills, tools and the Program's account of itself | How to undertake a familiar task and how to recognise the limits of the method |
| [Engineering Tools][eng-tools] | Open-source, offline software (`englib` CLI, Python API and optional local MCP) for building local reference libraries, checking evidence and recorded decisions, preparing datasets, comparing model runs and rehearsing and evaluating engineering application operator interactions | Which offline checks, comparisons and rehearsals run on local material, independently of private holdings or any mandatory Library method |
| Reference Library | Source collections and tools for finding, comparing and checking information against originals | What evidence an inquiry can reach and how a reading can be challenged |
| Models R&D | Development and evaluation of specialised models | What an agent can learn to notice or do with the means available to it |

Engineering Tools separates generic, reusable software from both private
holdings (Reference Library and Models R&D) and shared methods (Chirality
Library). Each project decides which releases, if any, it adopts.
Engineering Tools mandates no Library method, and Library methods remain
usable by hand without it.

Piping engineering is a principal use of the research today. The same
open-source tools, research practices and ways of developing models can
serve other domains. For example, a project team could use the research
tools to compare contract amendments with the clauses they change. It
could train a local model to spot a change in responsibility and, through
Dispatch, give it that part of a larger review. The team would need
relevant sources and an independent way to judge its readings. Success
in one field leaves performance in another open.

## How the whole is discoverable from its parts

At the scale of the Program, the projects are the points of entry.
Within a project, a person might start from a single figure in an
estimate. At either scale, the work should reveal enough of its purpose,
meaning and grounds for an agent to orient itself and find where a
particular question leads next. This is the architectural application
of the [Framework's fractal property](thesis/CHIRALITY_FRAMEWORK.md#34-the-fractal-property).

An organisation brings established practices to a project. An agent
learns those practices from the people and their records. The shape
of a new job is open. People decide how to divide it, which
relationships matter and what to keep as they learn. The project
documentation carries that understanding forward where the next
participant will need it.

A [dependency graph](thesis/04_architecture.md#435-the-four-structures)
can show which work needs which inputs. A note on a drawing can
point to the agreement that made the design possible. **Attention
selects a path.** A person's steering, a skill or a workflow can
guide an agent along one branch and leave the others unexplored.
Wherever it arrives, the agent should be able to orient itself again.
A new finding can give the person a reason to pursue a relationship
nobody has recorded yet.

### One possible composition

*Can we offer Week 12?* In the [fictional Northbank proposal][earlier-schedule]
the revised schedule calls for the process engineers to confirm
suction conditions in Week 3. An agent starting at the finish date
can follow the piping study to that input. **A need commits nobody
to supply it.** The schedule could look identical whether or not the
process engineers have agreed. The proposal lead needs their undertaking
before counting on it.

Suppose they can offer a range in Week 3. The piping lead
recognises that some studies can start with a range. The planner can
now examine a different division of the work. A tool can repeat the
schedule calculation consistently. A skill can help an agent recognise
which commitments to check. The people involved decide whether the
earlier finish is worth the additional review.

The same principle applies within Chirality. To find out why a method
is missing from App, follow [App's selection][app-library] to the
[chosen Library edition][selected-skills]. To find out whether a
correction reached a particular practitioner, follow the relationship
further, into the version and any local variation they actually used.
The question determines how much context is enough.

## How the Program learns

**Root** examines experience anywhere in the Program, including its
own practice. A finding can lead to a change where it arose, in
another project or across several. It can even give reason to
reconsider a proposition in the thesis or Framework. Each project
decides what to take up. The [test of an improvement](thesis/CHIRALITY_FRAMEWORK.md#6-the-axiom)
comes when someone tries to do the work again. If the maintenance
question leads to a new Library method, can the next team discover
an assumption the original engineers missed?

**Fleet** independently looks after the machines and services supporting
development. The capacity available to a team influences what it thinks
is worth building. A design that works well where it was developed can
quietly assume that everyone has the same resources. Fleet can make
that assumption visible. The product team can then decide what its
users should actually need.

**Start in the middle.** Give a new participant a result and a
question about it. Can they find the necessary context, recognise
when they have enough to act and discover a possibility the original
team missed? How much did someone else have to reconstruct for them?

## Basis of this design

This is the [Library's account](PRD.md#lib-06--keep-the-contributions-distinct-and-usable-together)
of the Program owner's direction, 1 January 2027. The projects are
in development. Each decides what it will implement and adopt. The
owner cleared the descriptions of private work here. The underlying
material remains with its custodians.

- [App at `43d2b9b`][app-current] selects [T3 Code 0.1.18][app-upstream]
  and [Library 5.4.0][app-library]. Its [reader][app-catalog] checks that
  edition. These selections identify build inputs. A particular installation
  or exchange needs its own evidence.
- [Engineering Tools v0.3.0][eng-tools] at [`fbd6f31`][eng-tools-readme]
  (MIT) supplies 41 offline commands and four read-only local MCP
  research tools, verified on invented fixtures. It requires no account,
  cloud service or private holdings. Its checks and rehearsals do not
  substitute for professional judgment or live application qualification.
- The Dispatch proof covers recovery of a bounded synthetic check with
  a known answer. Inspecting a worker's complete conversation and
  continuing an open-ended assignment are design goals.
- SWBPIPE's [supplier constraint][pipe-supplier] and [assistant requirements][pipe-assistant]
  at `40e6e03` still name Engine and reserve file operations for the person.
  The SWBPIPE owner decides how to reconcile those terms with the design
  above. [Engine remains retired][engine-closeout].

[Chirality App][app-notice] is independent of T3 Tools, Inc., the
publisher of [T3 Code][t3-license]. T3 Tools, Inc. does not endorse or
maintain Chirality App.

[Earlier architecture and implementation evidence][previous]

[t3]: https://github.com/pingdotgg/t3code
[pi]: https://github.com/pingdotgg/t3code/blob/54edf6af83e72fefa86c2977afdd762b9075101c/docs/user/providers-pi.md
[delegation]: https://github.com/pingdotgg/t3code/blob/54edf6af83e72fefa86c2977afdd762b9075101c/docs/user/subagents.md
[app-purpose]: https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/docs/PRD.md#1-purpose
[app-responsibilities]: https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/docs/PRD.md#3-the-apps-responsibilities
[layout]: https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/docs/PRD.md#how-much-space-should-we-leave
[corridor]: https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/docs/PRD.md#what-did-we-count-on-when-we-kept-one-corridor
[pipe]: https://github.com/sgttomas/SWBPIPE/blob/40e6e03a9c4020eff41e9f675113deb42d827d4f/docs/PRD.md#swbpipe-and-other-applications
[earlier-schedule]: https://github.com/sgttomas/chirality-library/blob/91ecb08119ae2d12d7ed95b9599e0e5dec1b76b2/docs/SYSTEM_ARCHITECTURE.md#one-possible-composition
[app-library]: https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/methods/library.json
[selected-skills]: https://github.com/sgttomas/chirality-library/blob/f07ba047d05c061531b3fb4cf20a43d592a39fdc/skills/README.md#choose-a-method
[app-current]: https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/README.md
[app-upstream]: https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/frontend/upstream.json
[app-catalog]: https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/methods/catalog.mjs
[eng-tools]: https://github.com/sgttomas/engineering-tools/releases/tag/v0.3.0
[eng-tools-readme]: https://github.com/sgttomas/engineering-tools/blob/fbd6f31990f57e09f11315b6823a755f87b18238/README.md
[pipe-supplier]: https://github.com/sgttomas/SWBPIPE/blob/40e6e03a9c4020eff41e9f675113deb42d827d4f/docs/PRD.md#L891-L897
[pipe-assistant]: https://github.com/sgttomas/SWBPIPE/blob/40e6e03a9c4020eff41e9f675113deb42d827d4f/docs/PRD.md#L702-L742
[engine-closeout]: https://github.com/sgttomas/chirality-engine/blob/c1ec19b7f59ef264c0c97d75c8042aa5941bf7e5/CLOSEOUT.md
[previous]: https://github.com/sgttomas/chirality-library/blob/7058d8c15baec2928264b7365772a31e3dd2c709/docs/SYSTEM_ARCHITECTURE.md#how-the-architecture-changed
[t3-license]: https://github.com/pingdotgg/t3code/blob/e951d0e8a5d864082c8deca6ad2bce1c3992a860/LICENSE
[app-notice]: https://github.com/sgttomas/chirality-app/blob/43d2b9b5e4f375e594c3914a5d7bf4f2aebc6cac/THIRD_PARTY_NOTICES.md#t3-code
