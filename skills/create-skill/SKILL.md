---
name: create-skill
description: Create or revise reusable instructions for an agent. Decide what generalizes, try the method on unfamiliar work and choose whether to register a skill.
metadata:
  kind: instruction
  surface: skill
---
# Create a skill

Start with the work a person wants to be able to undertake. What should
someone else be able to notice, decide or do without the original
conversation? A practitioner may have a working example, a difficulty
or an idea they have yet to try. Keep that distinction clear.

While the purpose is still open, the [Framework matrix](resources/framework-matrix.md)
may suggest an alternative worth trying. Use the original questions
when available and distinguish your interpretation from their wording.
Follow the idea into the work. A change in what the practitioner wants
to accomplish can change the method itself. No matrix exercise is required.

## Find the practice

Look for the same work by purpose and by the situation that prompted the
request. Try the [skill guide](../README.md#choose-a-method) and read
the relevant packages. Keep the source, root, name and revision distinct
when two methods share a name. Check which clients can see each location
before claiming a new name will win a search.

Where there is an example, trace one consequential choice with the
practitioner. Use permitted material to recover what prompted it, the
alternatives available then, the grounds for choosing and what happened
afterwards. Mark inferred intent. Where experience is missing, work
through a labelled illustration or try a small private variation. Leave
the claim of benefit open. Keep private facts, credentials, assignments
and grants out of the reusable method.

## Design the method

**Find what deserves to travel.** Reconstruct how a competent practitioner
would approach the choice. Consult the applicable practice, references
and tools. Explain which technique you would borrow, why it works here
and where its assumptions fail. Distinguish an obligation from a local
convention, a preference and a workaround. Ask the person which choices
they want to preserve for the next user.

For example, two estimates cover different work. The estimator aligned
them by equipment tag. Try a job on which tags repeat across sites.
Matching by tag alone now joins unrelated items. What travels may be the
technique of reconciling the populations before comparing totals. A
particular matching key may belong only to the first job.

**Try the strongest alternative.** A question may belong in an existing
method. Keep a calculation as a formula if that serves its users. A plan
can carry a short sequence. If people need a guided route that survives
handoffs, waits or changes of session, use [create-workflow](../create-workflow/SKILL.md)
to design the coordination. Keep each method reusable outside the run.
Commissioning executable coordination is a separate choice. A host may
evaluate code on save. Stop if the current means or a one-off correction suffice.

**Give the agent a way to do the work.** Show how to recognize the
occasion, find the relevant inputs, perform an operation and interpret
the result. Give a case in which a plausible answer would mislead.
Identify the next useful act when evidence is missing, when to stop,
what a person must judge and what the host actually controls. If the
method depends on another skill, say what it contributes, how to find it
and what remains possible without it. Trace other expressions, such as
a checklist, interface or program, that might still apply a different rule.

**Match the detail to the consequence.** Give a capable agent the
outcome and the grounds for choosing among sound approaches. Specify an
exact sequence where reversing two actions would cause a concrete error.
For an operation with side effects, say when to stop and how to check
what took effect before retrying. Trim advice that changes no decision.

## Prepare a private package

Use an authorized location outside discovery, watched directories and
loaders. If the host supplies a private draft control, establish what it
actually stores and who can see it. If there is no safe place to write,
present the proposed contents in the conversation. Leave the original
unchanged while the person considers the draft.

1. Choose a name of 1–64 lowercase letters, digits or single internal
   hyphens. Match the directory name. Write one `SKILL.md` using the
   [template](../SKILL_TEMPLATE.md) if helpful. Use a short description
   that distinguishes occasions for use from similar tasks. Try the
   name and description alone on a likely request and a near miss.
   Keep tool inventories and occasional procedures out of discovery. A plain
   document outside the package does not register a skill.
2. Give the reader enough to begin, follow the consequential choices,
   examine the outcome and return a partial result honestly. Say when
   to stop, what can continue independently and who decides. Put
   occasional details in resources linked from the step that needs them.
   Keep essential limits in the entry, which may be all the agent receives.
   Keep the reusable method in one source.
3. Add `execution.json` with the intended roles and any narrower tool
   or command limits. Read the [selection contract](../README.md#selection).
   No missing file implies permission. Do not translate any limit into
   `allowed-tools`. Name the same consequential limits in the instructions
   for readers on a host that ignores the companion. This method itself
   uses [its own declared roles](execution.json) within the actual brief.
4. Include the needed files, notices and licences. For outside dependencies
   state where to obtain them and how to check their version and availability.
   Check relative links, executable bits and all referenced paths. Keep
   symbolic links, hard links and private artifacts out of the package.
   Skill metadata maps strings to strings. Attribute a variation honestly
   and keep a project's adoption decision outside the package.

## Try the method before registration

Exercise the working case and vary one condition that should change the
result. Include missing support and a refusal. Try the method where its
author's example gives away no answer. Can the recipient recognize when
to adapt or decline it? What could still go wrong if someone followed it
exactly? Check the effect in the recipient's work, including what they
could do without the author. Compare what the person needed to decide,
what reached the agent where observable, what the host could enforce
and what actually happened. A valid header establishes none of these.

For a claim about agent conduct, have fresh agents try the earlier and
proposed means separately on the same cases without the author's
conclusions. Supply only the task, permitted inputs and tools they
would ordinarily have. Include the difficulty and an earlier success.
Keep the original test available if the revision also changes how success
is judged. Check for lost choices and extra work. Distinguish a usable
package, observed conduct and benefit in subsequent practice.

Present the exact instructions, resources, permissions, differences and
proposed destination for human inspection. Invite changes and repeat the
affected checks after a revision. Let the person keep it private, decline
it or choose whether and where to register it. No discovery or registration
grants an assignment.

## Register only the chosen copy

For a project or personal skill use the authorized host control or create
a new package without overwriting another entry. Verify the accepted
files, modes and limits at the destination. For a revision, use the
project's normal change procedure and check that the intended source is
still the one being revised. A name collision alone never authorizes
replacement. Leave the previous work intact on failure. Report any
unverified registration or delivery and identify the next responsible
participant. Do not execute the skill as a side effect of saving it.

For a bundled Library revision, use [the Library's change procedure](../../AGENTS.md).
The Git proposal is the draft. Edit the source and its navigation in
`skills/catalog.yaml`, inspect the complete change, then follow the
[authoring checks](../README.md#change-a-bundled-skill). Check affected
consumers, other expressions of the same method and a fresh reader's
ability to use or decline it. Registration in this Library changes no
installed client or project selection.
