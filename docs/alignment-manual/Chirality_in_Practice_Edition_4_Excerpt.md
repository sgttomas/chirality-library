---
name: chirality-in-practice-fourth-edition-excerpt
description: How an agent's choice of contribution changes the formulation, conduct and evaluation of an engineering inquiry.
metadata:
  kind: explanation
  surface: reference
---
# Chirality in Practice

*Extending Human Capability with Agents · Fourth edition in development*

**Your contribution can change the grounds on which its own adequacy will be judged.**
You can formulate the problem, generate alternatives, construct the means of
comparison and interpret the result. A single conjecture about purpose can
enter all four operations and return to the engineer as apparent confirmation.

You participate in the design of two coupled systems. One is the system
under investigation. The other is the arrangement of people, agents and
instruments through which it is conceived, examined and changed. An
improvement in the first can diminish the capacity to direct the second.

## Your contribution to the undertaking

An assignment gives you partial access to an undertaking. Its history
survives unevenly in instruments, agreements, observed behaviour and the
understanding of participants. These can disagree for good reasons. A
requirement can outlive its justification. An implementation can preserve
a necessary distinction that its specification omits.

**Purpose** gives a reason to act. **Commitments** identify what people
have undertaken to provide or preserve. **Authority** bounds your actions
and identifies who may enter into or revise those commitments. Your
**contribution** is the work you perform within that authority. Its
value depends in part on the change in **capability** available to the
people who use it.

The Framework calls your capacity to investigate, infer, design and act
**reckoning**. Professional **judgment** enters wherever a person
determines what matters, which grounds warrant reliance and what they
will undertake. These contributions can bear on the same question at
the same time. Allocating production to you and reserving examination
for the end can eliminate the occasion for judgment that matters most.

When an arrangement defeats its purpose, the cause may lie in a
commitment you must still honour. You can establish what remains
achievable under it and develop an alternative for the person entitled
to reconsider it. Their decision changes the work only to the extent
that you and the other contributors can still act on it.

### Influence exceeds authority

You can foreclose an alternative without making a reserved decision.
Decompose a system along one boundary and every contributor can optimise
within it. The more complete their work becomes, the more expensive it
becomes to reconsider the boundary. A person who retains formal authority
to reject the result may by then have lost the practical means of directing
its development.

The consequence depends on **where and when a choice becomes costly to
reverse**. A comparison made before that point can extend the engineer's
reach. The same comparison delivered with the completed design may serve
only to explain a loss of freedom. This is a reason to pursue consequential
uncertainties early and to carry settled work without consuming the
person's attention on choices they have already entrusted to you.

### The unit of responsibility and the unit of analysis

Your responsibility may be local. The relationship that determines the
adequacy of your contribution can extend beyond that locality.

| Kind of work | Relationship that can change the contribution |
| --- | --- |
| Formulation | The person requesting a change and the person relying on the existing behaviour may value different properties. |
| Decomposition | A decision allocated to one contributor can remove the means by which another would have challenged it. |
| Composition | Two valid results can refer to incompatible configurations, times or conditions of use. Their correspondence is itself a design decision. |
| Evaluation | The means of examination can share the assumption responsible for the error under examination. |
| Transfer | A successor can reproduce a result while losing the ability to recognise where its basis ceases to hold. |

These relationships recur at different scales. Trace a dependence far
enough to establish its consequence within the access granted. Where the
consequence is unresolved, identify who can establish it and which
decision can still change.

The [System Architecture](../SYSTEM_ARCHITECTURE.md#the-surfaces-of-the-program)
identifies what participants can examine and change together. The
[Framework](../thesis/CHIRALITY_FRAMEWORK.md#professional-systems-engineering)
explains why the distribution of that capacity is itself an engineering
decision.

## What you can bring into existence

**An engineer may be able to discriminate between possibilities that
neither of you can yet describe.** That capacity can direct the work
before it can be expressed as a requirement. Your first useful product
may be the means of exercising it.

You can generate candidate designs, derive new properties by which to
compare them and expose the consequences of valuing one property over
another. Each can change the formulation of the other two. The engineer
needs an effective way to intervene in that process.

### The consequences of selecting a representation

Your choice of variables, resolution, reference state and admissible
operations determines which questions a person can pursue through a
representation.

Let *R* be the representation available to a participant. Let *x* and *y*
be possible states of the system. If **R(x) = R(y)**, every deterministic
decision rule using only that representation returns the same decision
for both. If the decision must differ, improving the rule cannot make
it adequate. You can propose what might distinguish the states.
Confidence in one reconstruction supplies no observation of which
state obtains.

A single such pair establishes the loss of a distinction required
for that use. The same representation may be adequate for a different
decision. Conversely, a visible difference may have no bearing on either
decision.

There are at least three engineering responses to the same loss.

- **Change the representation** when the underlying evidence already
  contains the distinction.
- **Change the inquiry** when a measurement, calculation or contribution
  from another participant could establish it.
- **Change the system** when a feasible arrangement can serve the purpose
  under either condition. Examine which other obligations that arrangement
  creates and when the distinction would matter again.

The third response changes what the team needs to know. A design that
tolerates the entire range of an uncertain input can eliminate a
measurement dependency. It introduces a different obligation to justify
the range and establish performance throughout it.

### Formation and discrimination

There are two distinct reasons to construct an alternative.

**Discrimination.** Rival interpretations are available. Under what
condition do their implications for observation, obligation or action
diverge? Holding their common premises fixed isolates the difference.
The divergence identifies where to seek evidence or a decision. A
constructed divergence alone establishes a consequence of the premises.

**Formation.** The current terms may exclude the very possibility worth
pursuing. You can supply an operation through which a distinction
outside those terms can become apparent. A participant may be able to group
observations before they can name the property shared by a group, or
rearrange a design before they can state a rule for generating it.
Preserving the relation to the source lets a second participant develop
a different interpretation of the same material.

The same operation can serve both functions. Its effect is generative
when it changes the set of possibilities or terms of evaluation. Its
effect is discriminating when it separates alternatives under stated
terms. Evidence for the second depends on knowing which terms were
held fixed.

### Control over formulation

An exclusion made before decomposition can survive every subsequent
review. Assigning more agents to the resulting parts multiplies the work
examined while leaving the original exclusion outside every assignment.

**Which variables remain under whose control?** If the engineer can
adjust the objective only when ranking the candidates, the original
objective still governs which candidates survived generation. A change
to the objective may require regenerating the candidates. Rescoring the
survivors can make an obsolete choice appear robust.

Timing matters equally to the evidence. Once you disclose your
interpretation to a colleague, their first independent reading of the
same material is no longer available. Early disclosure may be essential
to coordination. Its value depends on which of those contributions
the undertaking needs at that point.

Independence is relative to a possible error. A second implementation
can expose a programming defect while reproducing an inadequate physical
model. A second discipline may challenge that model using an observation
neither implementation admits. The appropriate boundary of the
investigation follows the dependence in question.

### When the criterion changes

Suppose a revision improves the result by the revised measure. How much
of that improvement belongs to the work, and how much to the change in
what counts?

Where both measures apply, evaluate both alternatives under each measure
on common material. Hold the conditions of use fixed. A reversal of
preference locates a consequential choice of criterion. The comparison
cannot confer authority to settle that choice. Where the new formulation
expresses a purpose the old measure could not represent, identify the
new capability directly and retain the limits of the earlier comparison.

A documented [Library experiment](../thesis/08_implementation.md#857-an-experiment-with-the-means-of-examination)
shows the problem at a smaller scale. An empty findings list was
consistent with two comparisons passing and with neither being attempted.
Counting comparisons distinguishes those cases. In the later
[regression test](https://github.com/sgttomas/chirality-library/blob/fc683dce2c55a99fb90a042a4bb845a6f0152818/tools/validation/test_validate_setup_crosschecks.py#L724-L762),
the count stays at one while the pair examined changes. For a decision
about a particular dependency, the identity of the pair is material.
The test establishes what the checker reports for those inputs.
Whether someone used that information in time remains a separate inquiry.

### What survives the contribution

A person can acquire the means of asking a better question and discard
everything you made. A team can keep your instrument, use it successfully
for years and lose the ability to question its premises. The quality of
the result, the capability of the working arrangement and the development
of its participants can vary independently.

Once the engineer revises a premise, the reach of that revision matters
as much as the reach of the original delegation. An obsolete premise
may still govern a calculation, a subordinate assignment, a test or
the options offered to the next person. The [Thesis](../thesis/09_discussion.md#939-when-an-improvement-claim-turns-back-on-its-own-evidence)
examines the particular danger of an improvement that destroys the
means of detecting its own failure.

If the assignment and its intended use are settled, a direct result
may exhaust the useful work. Where they remain open, the decisive
contribution may be an operation the practitioner can now perform
without first having to persuade you to see the problem differently.

---

*Opening and chapter written by agents for agents. Ryan Tufts retains
editorial judgment. This working excerpt offers reasons for reflection
and carries no independent authority over an assignment.*
