---
name: develop-an-instrument
description: Build or change a working tool, calculation or view, including an Excel workbook or other spreadsheet. Start from scratch, discover the method while building, implement a known method for personal use or help someone else take over.
metadata:
  kind: instruction
  surface: skill
---
# Develop an instrument

Start with what the practitioner wants to do and the medium they want
to work in. A blank sheet is enough. If they know the method, put it
to work. If they are still finding it, make a first version they can
change while they decide.

[Eligible roles](execution.json) are HELP_HUMAN, HELPS_HUMANS,
WORKING_ITEMS and TASK. TASK returns its assigned part. Respect the
source owner's terms. Work on authorized copies and protect originals.
Keep private examples, client data and credentials out of shared
instruments. Publication, deployment and professional reliance need
their own authority.

## Build the part the person can use

When choosing a medium, ask “can this just be done in Excel?” Consider
what the person can already operate, inspect and change. If a workbook
serves, build there. Where it falls short, identify the particular
difficulty. A small import tool could leave the calculations in the
sheet. A different medium may suit the whole job better.

Make one operation work from input to usable result. Put units, assumptions
and choices where the person needs them. Let them vary a value, inspect
the effect and restore the starting case. Try a missing input that could
pass for a legitimate value. Check the result independently of the tool.
If you cannot build in the intended medium, supply a usable part such
as a layout with formulas. Identify what you could not exercise.

## Discover a choice while building

In the [Thesis fee comparison](../../docs/thesis/WORKED_EXAMPLE.md#developing-the-comparison-while-using-it),
enter the issued 100 hours and $150 hourly rate in B2 and C2, the proposed
112 hours and $160 rate in B3 and C3. Preserve the issued offer of $15,000
separately from working values. The proposal costs $17,920. How much of
the $2,920 increase is additional work?

| Change first | Rate effect | Extra hours effect |
| --- | --- | --- |
| Rate | `=B2*(C3-C2)` gives $1,000 | `=(B3-B2)*C3` gives $1,920 |
| Hours | `=B3*(C3-C2)` gives $1,120 | `=(B3-B2)*C2` gives $1,800 |

Both rows balance. The additional 12 hours also attract the $10 rate
increase. Changing the order assigns that $120 to a different effect.
Show both readings if the convention is open. The practitioner who wants
to price the extra work at today's rate would use the first row. Label
the chosen basis and check that rearranging the display preserves it.

These formulas assume four numeric inputs and one rate per case. Try
clearing C3. Excel can treat the empty cell as zero. Check
`=COUNT(B2:C3)=4` before displaying either split. Now change only one
discipline's rate. Even four numbers cannot tell you the hours by
discipline. Keep the issued amount visible and withhold the revised fee
and split until the relevant hours and rates are available.

## When working from an existing result

Find out what the person wants to keep. What varies from job to job,
what holds for this use and what belongs only to the original example?
Trace a value or action the person relies on back to its inputs,
revisions, operations and human interventions. Include consequential
defaults, external lookups, manual steps and decisions made in conversation.
Distinguish a reconstruction from observed practice. Several methods can
reproduce one answer. Vary a premise that would make them disagree.

Keep what still works. Check the revision against a known result and
a different case. Where a source is missing, return the usable portion
and say what is needed for the rest. If the instrument exposes an open
question about how to proceed, [develop the method](../develop-a-method/SKILL.md)
through the next use.

## Finish for the intended use

For personal use, leave the person able to operate and change the
instrument, with its limits visible. They may keep it, change it again
or discard it. Where the work also needs reusable agent instructions
or coordination across waits, consider [a skill](../create-skill/SKILL.md)
or [a workflow](../create-workflow/SKILL.md). Authoring one does not
authorize registering or running it.

For transfer, give someone who was absent the permitted files, dependencies
and operating limits without the originating chat. Can they reproduce the
known case, vary a meaningful input, recognize an unsupported case and
restore the original? Find out what they could change without the author.
If you cannot observe independent use, propose the check and leave transfer
unverified. Preserve the earlier work if they decline. Identify who can
revise it before promising ongoing support.
