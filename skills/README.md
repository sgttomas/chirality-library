# Chirality skills

A skill gives a person or agent a method for doing a piece of work.
The brief identifies the work at hand. The person and project decide what
may be done. A T3 Code Workflow is a separately authorized program.
This collection contains 35 skills and no executable T3 Code definitions.

## Three ways to begin

| I want to… | Start with | What I could have in hand |
| --- | --- | --- |
| Think through a question | [Develop my thinking](develop-my-thinking/SKILL.md) | A sketch or calculation I can vary, even if I discard it afterwards |
| Find a way to accomplish something | [Develop a method](develop-a-method/SKILL.md) | A way to proceed that I can try, revise or put into a tool |
| Develop the means by which we work | [Engineer the environment](engineer-the-environment/SKILL.md) | A change to what people and agents can see, do, examine or correct |

Start anywhere. If you want to make a spreadsheet, go straight to
[Develop an instrument](develop-an-instrument/SKILL.md). Building the
sheet may reveal a choice about how to do the work. You can develop
the method right there. A change in how you work can also be useful
without a tool.

## Choose a method

If you are unsure which question to ask, try the [Framework matrix](create-skill/resources/framework-matrix.md).
Bring one decision or work product. A single question can be enough.
The matrix travels with `create-skill` and can be read independently.
To include it with that skill in a resolved brief, request
`--resource resources/framework-matrix.md`. A link in another entry
does not load its contents.

| Question | Active methods |
| --- | --- |
| What can we undertake with these inputs? | [Define work](define-work/SKILL.md), [prepare a working design basis](prepare-sources-and-dbm/SKILL.md), [state a need](dependency-extract/SKILL.md), [choose what can proceed](construct-local-work-graph/SKILL.md) |
| What should the software do? | [Form product requirements](software-prd/SKILL.md) or [examine an existing product](reverse-engineer-software/SKILL.md) |
| How should we divide the work? | [Project decomposition](project-decomp/SKILL.md) and [software decomposition](software-decomp/SKILL.md) |
| How do we establish or change a project? | [Set up the work](project-setup/SKILL.md), [author a scope](scope-of-work/SKILL.md), [amend it](scope-change/SKILL.md), [independently examine the consequences](audit-scope-closure/SKILL.md) |
| How can I try a different way of doing this? | [Develop a method](develop-a-method/SKILL.md) |
| Can we make this work in Excel, improve an existing tool or let someone else use it? | [Develop an instrument](develop-an-instrument/SKILL.md) |
| Can I build a data application? | [Establish the domain basis](domain-knowledge-intake/SKILL.md), [bind calculations](analysis-binding/SKILL.md), [design and specify](data-app-spec/SKILL.md), [build from the accepted specification](data-app-build/SKILL.md) |
| Where do the work and its commitments disagree? | [Reconcile a change](bounded-reconciliation/SKILL.md) or [examine an undertaking in both directions](reconciliation/SKILL.md) |
| What should we keep or change about the practice? | [Reflect on work](reflect-on-work/SKILL.md), [compare local adaptations](compare-library-derivations/SKILL.md), [write reusable agent instructions](create-skill/SKILL.md) |
| How can people follow a sequence, revisit a step and resume after a wait? | [Create a workflow](create-workflow/SKILL.md) |
| I keep correcting the same decision. What could the next agent encounter differently? | [Engineer the environment](engineer-the-environment/SKILL.md) |
| What did the proposed solution silently decide? | [Discover what you decided for me](discover-what-you-decided-for-me/SKILL.md) |
| Can we proceed without settling this unknown? | [Engineer away the uncertainty](engineer-away-the-uncertainty/SKILL.md) |
| Are the figures comparable for this use? | [Question the comparison](question-the-comparison/SKILL.md) |
| How can I independently examine someone else's work? | [Conduct an independent review](conduct-independent-review/SKILL.md) |
| What will the system actually do under changed conditions? | [Exercise the system](exercise-the-system/SKILL.md) |
| Can contributors safely develop and check this software? | [Software activation](software-activation/SKILL.md) |
| Does the rendered interface match its design contract across themes and sizes? | [Visual verification](visual-verification/SKILL.md) |
| What code entropy, redundant tests or recurring mistakes have accumulated? | [Slop audit](slop-audit/SKILL.md) |
| When should a subtask be offloaded to a local model server vs. kept on a frontier model? | [Local-model delegation](local-model-delegation/SKILL.md) |

A situation can also suggest where to look. If the test passes but a
colleague still gets the old answer, try [bounded reconciliation](bounded-reconciliation/SKILL.md)
and trace the changed rule to the caller. If a project copy has acquired
an important local difference, [compare the derivations](compare-library-derivations/SKILL.md)
before replacing it. If neither method fits, describe the difficulty in
the brief and decide whether to [develop a skill](create-skill/SKILL.md).

**Software activation** works independently or [during setup](project-setup/resources/software-activation.md).
It prepares the development environment. **Exercise the system** can
challenge a claim about any working arrangement. **Conduct an independent
review** starts with a non-author, an identified result and the governing
basis. The project sets the review rule. **Reflect on work**
asks what that experience should change, including the purpose itself.
**Question the comparison** examines whether the figures support the
inference. For example, a report can correctly compute a lower average
while omitting work still in progress. Exercise the reporting system
to see which records reach the reader. Question the comparison before
concluding that the work got faster.

## Selection

Read the relevant `SKILL.md` and its linked resources. The complete
package is the folder. To select a method with the Library resolver,
use `Skill: dependency-extract` in a structured brief or run this from a
Library root with Python 3.12 or later and PyYAML.

```sh
python3 -B tools/skill_runtime/resolve_skill.py --root . --role TASK \
  --skill dependency-extract --resource resources/brief.md
```

Inspect the returned origin, context and limits. A selection alone grants
no write access, starts no agent and runs no program. A standalone Markdown
file establishes no package identity. The [resolver guide](../tools/skill_runtime/README.md)
covers structured assignments, command targets and local roots.

Use strict JSON syntax for `skills/catalog.yaml` in every root. The
[bundled catalog](catalog.yaml) specifies navigation. The [index](index.json)
lists each package once with its source, source root, kind, name, entry,
restrictions, inventory and package digest. A qualified identity looks like
`chirality-library:bundled:skill:scope-change`. For a caller combining roots,
show each qualified match in project, user, bundled precedence. A malformed
higher entry blocks unqualified selection. Never silently fall through.
The resolver checks one declared root. Check the actual host before relying
on discovery order, delivery to an agent or enforcement.

`Skill: create-skill` selects the method for writing agent instructions.
`Skill: create-workflow` selects instructions for designing and writing
a T3 Code Workflow. Consult the upstream `t3-workflows` skill for the
target server's programming interface. It is a separate source.

Each package declares eligible roles in `execution.json`. A missing file
or role list fails selection. An empty list admits none. Any declared
capabilities and commands further restrict the role, host and brief.
`allowed-tools` pre-approval is forbidden. A host that ignores these files
must provide its own enforcement if a restriction matters.

## Use a package

Keep the entry, resources, execution conditions and [licence](../LICENSE.md)
together. Links leaving the package refer to the same Library revision.
Preserve the directory layout or supply those prerequisites explicitly.
For example, [scope-of-work](scope-of-work/SKILL.md) needs the shared Python
tools under `tools/scope_of_work/`. The [data application checks](data-app-spec/SKILL.md)
use their package's own formats and tools. Test a copied package away
from its author's checkout before relying on it.

A Library archive supplies an identified collection, without registering it
in any host. For a private variation keep the draft outside discovery and
loaders until the person chooses a destination. Keep the original and the
variation distinguishable even if their names match. The Library maintains
the shared skills, including those contributed by Chirality App. App owns
the interface and examples it offers alongside them. Other projects can
maintain their own methods independently. To supply them through the v5
resolver, use a separate project or user root following the resolver guide.

## Change a bundled skill

Use [create-skill](create-skill/SKILL.md) and the [development entry](../AGENTS.md#chirality-library-development-entry).
Inspect the source, linked resources, declared roles and intended changes
to commands. Check affected callers before changing the catalog. For an
authorized edit to the Library's own packages, generate the proposed
integrity file separately from the index.

Identify any directories where the host watches for executable workflows.
Keep the skill collection outside them. For each known location add
`--loader-root PATH` to the builder commands below. This checks resolved
path overlap before writing. Supply any watched links into the collection
as separate paths. The builder does not walk a watched directory, discover
a host's loaders or establish what a running host did.

```sh
python3 -B tools/validation/build_skill_index.py --refresh-integrity
git diff -- skills/integrity.json
python3 -B tools/validation/build_skill_index.py
python3 -B tools/validation/validate_skill_metadata.py --json
python3 -m pytest tools/validation/test_skill_catalog.py
```

The [integrity file](integrity.json) binds each package's relative paths,
contents and executable bits to the reviewed Library. Compare the digest
changes against the intended source edits. Generating new digests cannot
establish trust in an unknown tree. Use tools and reference data from
an independently verified edition when checking a copy. An ordinary index
rebuild never replaces the reference. The resolver checks bundled packages
even without an index. Keep Python bytecode outside bundled packages.
For local compilation set `PYTHONPYCACHEPREFIX` to a scratch directory
outside the Library. If a received package contains bytecode, check a
clean source copy before using it.

## Version 5 boundary

In 4.1.0, `create-workflow` described writing reusable instructions.
That practice became `create-skill` in 5.0.0. Identify the edition when
reading an earlier reference. `Workflow: create-workflow`, `--workflow`
and identities of kind `workflow` remain invalid, even in a brief that
also selects a valid skill. There is no translation or fallback. The
[three research lenses](../preserved/workflows/README.md) remain outside
the catalog as historical research. No lens or retired name is selectable.
