---
name: alignment-manual-readme
description: Books on Chirality and project management.
metadata:
  kind: explanation
  surface: reference
---
# Books on Chirality and project management

These publications develop the reasoning and experience behind Chirality's
practice. People and agents can read and question them together, or explore them
independently. The thesis develops the wider argument; the reflective book below
examines its relationship to actual work. Roles and skills supply selected
working methods, and each project retains its own commitments and authority.

For practical methods, see the [skill guide](../../skills/README.md) and
[roles](../../agents/). The [courses](../human-team-courses/README.md) provide
learning material for people. A book can inform or challenge a practice without
silently changing the instructions governing an undertaking.

## Chirality in Practice

**Maintained book, third edition.**
[Read HTML](Chirality_in_Practice_Edition_3.html) · [Markdown source and contents](Chirality_in_Practice_Edition_3.md)

*Chirality in Practice: Extending Human Capability with Agents*
examines the relationship among the thesis, experience across projects and the shared
library's means of working. It is also material that reflection can question
and revise. Reading it is neither an execution prerequisite nor adoption of
new project obligations. The third edition looks at how a product is defined,
how work is divided and examined, and how the experience of one project can
change a shared method. Its examples include a fee and schedule comparison,
the Engine and the SWBPIPE rebuild.

The [second edition](https://github.com/sgttomas/chirality-library/blob/library-v3.8.0/docs/alignment-manual/Chirality_in_Practice_Edition_2.md)
remains available at `library-v3.8.0`. The first
edition remains in this repository at the tag `library-v3.5.2`, at
`docs/alignment-manual/Chirality_in_Practice_Edition_1.md`. Library 1.0.1,
in the private `sgttomas/chirality` repository, retains the published first edition at its identified source, with its download
and change account.

Stable discovery link: `docs/alignment-manual/README.md#chirality-in-practice`.

## First readings on extended agency

These working texts can be tried separately or together. The third
edition and the twelve [Project Practice courses](../human-team-courses/README.md)
remain available on their existing terms.

| For | Reading | Source for an agent |
| --- | --- | --- |
| An agent considering what to contribute | [*Chirality in Practice*, fourth edition in development](Chirality_in_Practice_Edition_4_Excerpt.html) · Opening and *What you can bring into existence* | [Book excerpt](Chirality_in_Practice_Edition_4_Excerpt.md) |
| A professional engineer in any discipline | [*Professional Engineering through Extended Agency*, Course I](../human-team-courses/extended-agency/course-01.html) · Beginning before you can specify | [Course I](../human-team-courses/extended-agency/course-01.md) |
| An agent leading the course | [Common teaching guide](../human-team-courses/extended-agency/instructor-guide.html) · Start with the engineer's own work or an invented example | [Teaching guide](../human-team-courses/extended-agency/instructor-guide.md) |

For a lesson, give the agent the course and guide together. The Book
is optional reading. The excerpt carries no change to project
instructions and leaves publication of a fourth edition open.

## Reading and use

The [thesis](../thesis/README.md) develops the argument, and the book examines
its relationship to practice. Their contents allow a reader to explore relationships beyond the occasion that first prompted reading.

An external project's agent can use a selected role and skill under the
project's actual instructions. The books offer explanations and examples for
examination. The courses retain their own identified sources. In the Library, current
execution practice remains in AGENTS.md, the selected method and project instructions.

## Discovery and reliance

The book's named anchor is a discovery pointer to its maintained source.

Use the stable link for discovery. Where a decision, requirement or comparison
depends on exact content, identify the resolved edition and source revision in
its existing basis or change record. Git preserves the bytes. Add a content hash
only where a consumer needs one. Changing this index does not silently amend
an accepted requirement or rebind a historical fixture.

The alternatives have different costs. Versionless content would make every
link follow edits but hide edition changes from readers. Fully pinned links
preserve reproducibility but require deliberate updates. This index combines
stable discovery with named editions; current consumers still assess substantive
changes before adopting them. No read receipt or automatic adoption gate is added.

## Read and render

The HTML editions are self-contained, use local fonts and support print and
narrow screens. Edit Markdown and regenerate HTML rather than editing both.
The renderer requires the pinned versions in `requirements.txt`; it fetches no
resources. Use an existing suitable environment or install those dependencies
within the applicable project/host authorization.

For each edition, use its explicit source and output path:

```sh
python3 docs/alignment-manual/render_manual.py \
  --source docs/alignment-manual/Project_Management_for_Human_Agent_Teams_Consolidated_v9.md \
  --output docs/alignment-manual/Project_Management_for_Human_Agent_Teams_Consolidated_v9.html \
  --basis-date <YYYY-MM-DD> --basis-revision <full commit of the source> \
  --edition-label 'Management manual' --metadata-at-end
```

For Chirality in Practice, select its own Markdown and HTML paths with the same renderer
and use `--edition-label 'Chirality in Practice · Third edition'`. Commit the
reviewed Markdown before rendering and identify that source commit with
`--basis-revision`; its hash records actual source bytes. The source basis and
rendered form do not establish author acceptance or publication.

Add `--check` to verify without writing. The displayed revision identifies the
source used for rendering, not human acceptance. Check links and inspect the
result at desktop and narrow widths. Review content before preparing revised
Word/PDF publication layouts.

For the fourth-edition excerpt use `--edition-label 'Chirality in Practice · Fourth edition excerpt' --metadata-at-end`.
For [Course I and the teaching guide](../human-team-courses/MAINTAINING.md),
use `--edition-label 'Professional Engineering through Extended Agency · First readings' --metadata-at-end`.

## Historical manuals

Older manuals remain available for existing citations and selected uses. They
are historical sources, not prerequisites for reading *Chirality in Practice*.

## Project Management Manual

**Retained source: Consolidated v9.** [HTML](Project_Management_for_Human_Agent_Teams_Consolidated_v9.html) · [Markdown](Project_Management_for_Human_Agent_Teams_Consolidated_v9.md)

The `#project-management-manual` anchor preserves existing references. Historical
source retention does not require the book to explain its relationship to these
manuals or continue their account.

Earlier editions retain their identities for historical consumers. Their old
procedures do not override current instructions. In particular, App v4's original
project-definition basis named Consolidated v7, Field Book v1 and User Manual v3.
The current App v4 basis states its forward selection separately.

The owner retired the Field Book (v1, v2) and the Chirality Agent User Manual
(v3, v4) on 2026-10-23. The Field Book condensed the earlier Project Management Manual; the Agent User
Manual restated repository instructions, which are now the only home for current
practice. Their text is recoverable from the private `sgttomas/chirality`
repository, for example with
`git show 4ac1315672:docs/alignment-manual/Project_Management_for_Human_Agent_Teams_Field_Book_v2.md`
there.

Consolidated v7 Markdown was removed on 2026-11-04; the `software-prd` and
`reverse-engineer-software` workflows now cite chapter 2 of v9. Consolidated v8
(Markdown, Word and PDF) was removed from the working tree on 2026-10-23.

These earlier editions, the Field Book and Agent User Manual, and still earlier
files and review evidence remain in the history of the private
`sgttomas/chirality` repository, for example
`git show 4ac1315672:docs/alignment-manual/Project_Management_for_Human_Agent_Teams_Consolidated_v8.md`
there, and its `archive/pre-manuals-2026-10-09` and
`archive/pre-efficiency-cleanup-2026-10-09` branches.
