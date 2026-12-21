---
name: compare-library-derivations
description: Compare selected Library-derived project files with their actual sources and discuss which differences to retain, change or propose upstream.
metadata:
  kind: instruction
  surface: skill
---
# Compare Library derivations

Compare selected Library-derived skills or project documents when adopting a Library
release or when explicitly selected. The undertaking identifies the files and
target basis. The project's Agent 0 or coordinator owns the comparison.
For a delegated comparison, give the [eligible role](execution.json)
a read-only brief without write targets. A TASK returns the differences.
The skill's role list alone cannot enforce a read-only assignment.
The project's Agent 0 carries authorized edits and integration.
Adoption remains a separate project decision.

## Map the sources

Identify the current project files, the target Library edition or exact
candidate revision, and any prior reconciled edition. Check
[`metadata.upstream`](../../docs/document-metadata.md#library-derivation)
against the actual sources and adoption evidence, or establish the mapping
where the field is absent.

Adapted `AGENTS.md` and `init-prompt.md` map to relevant
sections of [project-entry](../project-setup/resources/project-entry.md).
For a skill, identify its actual source, package files and prerequisites.
Treat origin fields as claims to check against an independent reference.
A loose entry, a matching name or a missing companion cannot establish
identity, previous eligibility or authority.
Roles and methods consumed directly from the Library are resolved at their
selected basis. Product packaging and separately pinned assets retain their
own comparison and adoption routes.

## Compare and discuss

For instance, a changed resource can alter the meaning of an unchanged
entry. Check the whole package, the linked shared tools and the decisions
a reader or host would actually make. A difference in a definition used
by a program also needs examination at that program's point of use.

Use the instructions alone or compare identified skill roots with the
[read-only comparison tool](../../tools/skill_runtime/README.md).
For example, from a Library root with Python and PyYAML installed,

```sh
python3 -B -m tools.skill_runtime.compare_skills --local "$PROJECT_ROOT" \
  --proposed . --skill project-setup
```

Add `--prior "$PRIOR_ROOT"` for a three-source comparison. For a
different bundled revision supply its independently verified integrity
digest as described in the tool guide. A missing binding or command
target leaves the affected comparison incomplete. Inspect the identities,
files, role limits and policy differences. A comparison that examined
nothing gives no evidence of agreement. A file match cannot establish
delivery or enforcement.

Compare the prior Library source, current project adaptation and target
Library source together. Read upstream changes alongside local differences,
following corresponding subjects where a template spans several project files.
Examine meaning, authority, links and required resources, including source moves.

Without a prior baseline, compare the current adaptation with the target and
state that historical change attribution is unavailable. A full comparison can
establish a fresh reconciliation basis. Where mapping or source content is
unavailable, identify the gap and continue the comparisons it permits.

For each consequential difference, discuss its evidence, practical effect and
project reason. Settle whether to keep it local, change it locally, propose a
reusable improvement upstream, or leave it unresolved. Deliberate adaptations
can remain. Send upstream candidates to Library Agent 0 with the bounded
problem, source basis, proposed change and consequences.

## Reconcile and return

Apply agreed edits within the undertaking's authority and run the project's
proportionate document, link and metadata checks. For a skill, keep
the adopting project's reconciliation decision separate from string
metadata. Never put a nested `metadata.upstream` object in `SKILL.md`.
For project documents using the Library document schema, use the
optional `metadata.upstream` object for reconciled documents. Add or advance the
field only after the whole adapted document is reconciled against
the applicable source content of the recorded published edition, consequential
differences have justified dispositions, and required edits are present and
checked. Retained local adaptations permit advancement. After partial comparison
or unresolved applicability, leave the field unchanged; omit it where no
justified source/edition pair exists. If a candidate revision was examined,
check its final published source before recording that edition.

Return the compared files and exact bases, material differences and reasons,
dispositions, edits or proposals, checks and remaining decisions in the existing
conversation, PR or project location. For an incomplete comparison, identify the
usable result, unexamined bounds, missing inputs, next action and actor.
