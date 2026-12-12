---
name: thesis-worked-example
description: A fee comparison and a support arrangement under reconsideration.
metadata:
  kind: example
  surface: reference
---
# From a project decision to a software requirement and back

The first example follows a pricing question from a proposal into the
requirements and examination of a tool, then back to the proposal. The
second asks how far that reasoning carries into a physical design. Both are
illustrations. Neither reports client work or a test of a released product.

## Two meanings of additional fee

In the fictional [Alder Creek exercise](../human-team-courses/courses/07-project-definition.md#alder-creek-what-the-tool-must-do),
the team issued an offer yesterday. The hourly rate changed this morning.
The proposal lead asks an agent what it would cost to finish a week earlier.

| Basis | Hours × hourly rate | Fee | Process input due | Forecast finish |
|---|---:|---:|---|---|
| Offer R0 as issued | 100 × $150 | $15,000 | End of Week 3 | End of Week 6 |
| Same work at today's rate | 100 × $160 | $16,000 | End of Week 3 | End of Week 6 |
| Earlier finish at today's rate | 112 × $160 | $17,920 | End of Week 2 | End of Week 5 |

An estimator can defend **$1,920**. At today's rate the extra twelve hours
cost that much. A proposal lead can defend **$2,920**. That is how much more
the new plan costs than the offer the client received. The $1,000 difference
between those answers is the effect of repricing the original hundred hours.
Calling either number *the increase* without its basis loses information a
reader needs. The dates are premises of this exercise. The hours alone
cannot establish either date.

### What the software team has to discover

Suppose an agent finds that the existing workbook recalculates every
column when the rate changes. It can reproduce that behaviour perfectly
and lose the issued fee. The lead's wish to explain yesterday's offer
justifies preserving the issued basis. The workbook supplies evidence of
one way the team worked and of its limits. The lead must decide which
comparisons to require. Assume here that the lead wants both.

One contribution preserves and retrieves an issued offer. Another compares
plans. A third carries the comparison into a report. The comparison needs
the hours and rate as of issue, even if display and export are
developed separately. A single fee calculation can serve all three.
The software team can test the rule before the report exists. It cannot
yet establish that the recipient will see what the figure means.

### A test that could disappoint the team

Issue R0, close it, change the working rate and reopen it. Compare the screen
and the exported report with the issued offer and the independent arithmetic
above. Suppose both views now give $1,920 for both questions. They agree
exactly. Either could pass a check for agreement with the other. Both have
lost the difference that motivated the tool. Trying the two plans at the
same rate throughout would have concealed that error even from a reviewer
who calculated both answers independently.

Now give the report alone to someone who did not build the tool. Ask which
amount the client has already seen and how much of the difference comes
from the work sequence. If the values survive but the reader cannot
distinguish them, the examination has located a different fault.
Changing the arithmetic would leave it in place.

### Back at the proposal meeting

The earlier finish leaves $80 under the lead's $18,000 limit for considering
alternatives. Process has yet to commit to confirming suction conditions
by the end of Week 2. The lead can ask whether that input will be available
and which work would have to be repeated if it changed. Until then the
team can price the alternative and keep the original offer intact. Only
the lead can authorise issue in this exercise.

Suppose the price columns and their labels pass every check, yet the
export drops that unresolved condition. The lead has discovered something
about what a usable comparison is. If carrying the condition was already
required, the software team has a defect to repair. If the accepted
scope only covered fees, the lead can propose a change to the requirement.
In either case the immediate project can correct its report before issue.
Whether another project gains from the discovery depends on what its
team actually receives, understands and uses.

## Developing the comparison while using it

Suppose the proposal lead can work with an agent in a spreadsheet inside
the application. The lead places the issued and proposed fees side by
side. The agent adds a third column, pricing yesterday's work at today's
rate. The lead drags it between the other two. Now each step across the
sheet changes one thing. The lead asks to keep that arrangement.

What did the team just agree to keep? It might be the three columns, the
ability to distinguish two effects, or a particular convention for
attributing money to each effect. To find out, the agent offers to reverse
the order of the changes.

| Route from $15,000 to $17,920 | Effect of changing the rate | Effect of adding hours |
|---|---:|---:|
| Change the rate first, then add the hours | 100 × $10 = $1,000 | 12 × $160 = $1,920 |
| Add the hours first, then change the rate | 112 × $10 = $1,120 | 12 × $150 = $1,800 |

The total increase is $2,920 either way. The extra twelve hours also
attract the extra $10 per hour. The $120 appears under whichever change
comes second. The order of the columns has exposed a decision about
the meaning of the comparison. The lead wants to price the extra work
at current rates, so the first route serves this inquiry. A report that
silently switched routes could balance to the cent and still mislead.

### The first case the new tool cannot price

Now vary the exercise as proposed in [§9.4.8](09_discussion.md#948-a-second-accountable-professional-outside-software).
Only Piping's rate changes. With only the two totals of hours, the
practitioner and agent cannot calculate the revised fee. The application
could still display the issued offer. It could also show exactly which
inputs the comparison now needs.

Suppose the estimator supplies the following **invented allocation** for
this variation. Process stays at $150 per hour. Piping rises from $150
to $160. The original work includes 60 hours of Piping and 40 of Process.
The earlier finish adds eight hours of Piping and four of Process.

| Work | Piping | Process | Fee |
|---|---:|---:|---:|
| As issued | 60 × $150 | 40 × $150 | $15,000 |
| Original hours at current rates | 60 × $160 | 40 × $150 | $15,600 |
| Earlier finish at current rates | 68 × $160 | 44 × $150 | $17,480 |

The lead can now explain $600 of repricing and $1,880 of additional work.
The new increase over issue is $2,480. The earlier date still depends on
Process. Changing the fee has done nothing to obtain that commitment.

An agent could construct the first comparison from an issued offer,
a working copy and an existing pricing operation. A product with only
one rate would need a new way to associate hours and rates with
disciplines. A useful trial of the extension would reopen the original
single-rate case, calculate this variation and withhold the allocation
in a third case. A tool that fills in the missing split from the previous
project would fail the third case.

The lead may use the calculation for this proposal after appropriate
examination. To make the facility available to other teams, the firm
would also have to decide where the rates come from, who can change them,
which comparison its reports promise and who will maintain the operation.
The firm could commission a software team to adapt the tool for wider
use and maintain it as its practice changes. The working example has
already supplied a substantial part of the brief.
It has also identified a question the brief would have missed if the
agent had simply reproduced the first screen.

<a id="a-support-arrangement-under-reconsideration"></a>

## Reconsidering a support arrangement

The [piping case](08_implementation.md#852-evaluative-perspective-piping)
supplies the distinctions for this second illustration. Here the parties
could agree on a comparison and still have chosen an inadequate physical
model. The example gives no numerical result or engineering recommendation
and assumes no completed integration between the App and SWBPIPE.

## Establishing what the change is for

A designer is considering a support near an equipment connection. The current
arrangement raises a concern about access, and moving the support may address
it, but its consequences for the rest of the arrangement have not been
established. So the first useful question is which alternatives are worth
examining under the project's actual conditions.

Several kinds of consideration are already in play, and they play different
roles. Applicable obligations and the project's adopted constraints govern which
candidates may be used. The support's location and behaviour, the relevant
operating conditions, and the equipment interface make up a proposed physical
basis. A preference for easier access is a reason to investigate, and its significance
has to be understood alongside construction, operation, and maintenance. An unknown
condition stays unknown, even when a plausible assumption would make the
calculation convenient.

The person sets the intended inquiry and the authority for the agent's actions. That
authority might allow the agent to prepare and compare candidates while reserving
the adoption of a revised design basis. The host's permissions separately limit
which operations can run. These are different things: having a write tool
available does not authorize every change it could make.

Here the Library's normative emphasis meets all four questions. There is a subject to
represent, grounds to investigate, work to do, and a purpose against which the
consequences will be assessed.

## Making the proposal an actionable object

The agent needs to identify the support in a particular state of the model. It
must be able to inspect the information relevant to the proposed operation and
its limits. A
selected item on screen or an old transcript is not enough if the underlying
subject has changed.

A useful proposal says what would change and why. It keeps its basis attached,
so the application can tell it apart from a proposal about another revision.
Operation validation can check the application's declared preconditions and
refuse a stale or inadmissible request. Passing that check establishes only
those conditions. It does not establish that the proposed arrangement is a sound
engineering choice.

If applying the change is authorized and the operation runs, the outcome must
identify the changed state. If the response is lost, the participants need to
establish what happened before repeating the operation. An uncertain
acknowledgment leaves the outcome in question, even when the proposal itself was
clear.

The App's operative emphasis concerns this connection from perception to effect.
The interface should make the differences between a proposal, an attempted
action, an applied change, and an uncertain outcome usable at the next step. The
domain application supplies the actual objects and operation rules.

## Asking what the analysis establishes

The physical account and the analytical idealization serve different purposes.
The physical account can keep the access concern and the other design
constraints. The analytical model selects the conditions that the mechanical
question needs. The participants need to understand that selection, including
what it leaves out.

Missing material or loading information can prevent a particular analysis while
leaving other investigation possible. A sensitivity study, clearly identified as
one, may explore an assumption within authority. Its result must stay tied to
that assumption instead of quietly changing the project's adopted basis.

When an analysis returns a result, three questions remain separate. Numerical
verification asks whether the implementation calculates the stated model as
intended, within the examined cases and tolerances. Model applicability asks
whether the idealization and inputs suit this situation. Engineering adequacy
asks whether the proposed arrangement serves its intended use under the relevant
requirements and consequences. A comparison table cannot answer all three just
by reporting smaller numbers for one candidate.

Piping's evaluative emphasis makes these distinctions matter. A numerical defect
requires investigation of the calculation. A missing physical condition requires
examination of the model or its inputs. A candidate that obstructs maintenance
requires consideration of the intended arrangement. These findings can require
different actions, even when each first appears as an undesirable result.

## Comparing and choosing

Suppose the examination leaves two candidates worth considering. Their actual
advantages are not yet established. A useful comparison would set out the
criteria, the evidence for each claimed advantage, the assumptions, and the
unresolved conditions. It would also show where a candidate fails an applicable
constraint, instead of burying that failure in an overall score.

Some preferences can be negotiated: the participants can investigate whether a
different route, support location, or construction arrangement serves the
project better. They cannot make an unestablished condition true by preferring
its consequences. Nor does a favourable local result authorize an agent to waive
an obligation or make a reserved commitment.

The agent can prepare and criticize the comparison. The person exercises
judgment in deciding what matters, whether the grounds are sufficient, and what
to stand behind. That engagement has already shaped the inquiry. A
recorded acceptance identifies a particular act and subject. It does not prove
every assumption after the fact or fulfil every professional obligation.

## Letting the finding change the next undertaking

The outcome may reveal more than a need to move this support. If access was
missing from the represented design constraints, the physical account needs
correcting. If the agent could inspect result values but not their assumptions,
the application may need a better view. If a reusable method prompted analysis
before essential inputs were checked, the method may need revising. A control
that repeatedly interrupted useful investigation may need a different
implementation.

Each correction has a subject, evidence, and a boundary of authority. The owner
of the affected work carries it through repair and into the place where it is
used. Existing evidence can stay useful where the change does not affect what
that evidence rests on. A new finding does not require every unrelated check to
start again.

This is iteration among the three perspectives. Engineering evaluation can
change an operative arrangement. Experience with that arrangement can change the
proposed means of serving a normative commitment. Reflection can also show that
the original purpose or an adopted criterion needs reconsideration by the
appropriate person.

The four questions stay present throughout: what the work concerns, what
supports the claims, how a finding becomes effective action, and why that action
is worth taking. The example's value lies in keeping those relations connected
while the work develops.
