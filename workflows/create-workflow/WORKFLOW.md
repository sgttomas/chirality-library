---
name: create-workflow
description: Create or revise a reusable Chirality workflow through conversation, package it in the intended library, and verify discovery and readiness for reuse.
metadata:
  kind: instruction
  surface: workflow
---
# Create a workflow

Use this method when creating or revising a reusable workflow, including a
request to save a useful plan from ordinary conversation. The result is a
locatable method another person or agent can adapt to a later undertaking.
Choose the reasoning, writing approach, plan, and delegation that suit the work;
a small workflow can be a single file. The human reviews the proposed method
before it is registered for reuse. Work within the actual host permissions and
project authority; choose the agent roster and Git process that serve the work
under that authority.

## Establish purpose and destination

Understand what the workflow should accomplish, when it applies, and what a
useful outcome looks like. Use the conversation and relevant existing methods as
the basis; make consequential assumptions explicit. Distinguish reusable method
from this run's assignment, private facts, credentials, and local paths.

Use the selected library basis and inspect its current descriptor and package
before editing. By convention, registered project-specific methods live at
`<project>/.chirality/workflows/<name>/WORKFLOW.md`, and personal methods
useful across projects at `~/.chirality/workflows/<name>/WORKFLOW.md` where the
host reads a user library. Before writing anything, establish from the host
context which roots the host actually reads, where it takes a draft from if it
has its own review and registration controls, and how the accepted package
will be registered. Identify the destination before a file copy; a host control
may assign the destination during registration. If the human asked for a personal workflow and the host reads no user
library, say so and agree on the project instead. Editing a bundled library
is a separate library-maintenance scope; the Library's bundled source is `workflows/`.
Do not infer permission to change an installed bundle from permission to save a
personal or project workflow.

Inspect existing names in the relevant libraries. Under the Library's discovery
contract an unqualified name resolves project, then user, then bundled. A host
may follow that contract, resolve names its own way, or list candidates with
their sources and leave the choice to the person; establish which before
telling the human what a same-name package will do. Retain the selected
source-qualified identity (`source`, `sourceRootId`, `kind`, `name`) where the
host exposes it; otherwise retain the path or identifier available to you. Expose collisions and make an intended
revision or override clear. Preserve the prior revision through the library's
available revision mechanism or an authorized retained copy outside discovery;
do not overwrite unrelated work or silently replace a selected origin. If the
intended existing package is ambiguous, resolve that ambiguity before writing it.

## Write the reusable method

Explain the purpose, outcomes, and applicability in terms useful to a future
reader. Make these facts identifiable, using whatever prose and structure suits
the undertaking:

- Inputs and their source or quality requirements; outputs and where they go.
- Dependencies and the decisions or conditions that determine order, branches,
  iteration, and completion.
- Responsibilities where they affect execution, including who integrates
  contributions if delegation is useful. Respect active roles; TASK does not
  delegate. Name tools only when their availability can be established, and
  provide a practical fallback or limitation when needed.
- Checks that meaningfully establish output quality; treatment of incomplete
  inputs, failed checks, interrupted work, recovery, and handoff.
- Which requirements are essential and which choices a later agent should adapt
  to the domain, scale, risk, and human's purpose.

Keep run-specific scope and permissions in the assignment. Parameterize useful
variation and explain how to supply it, without inventing an exhaustive form.
Carry forward applicable domain constraints and human checkpoints; repository
software-development governance is not a default for general App workflows.
Use examples or supporting resources only when they improve reuse.

## Review before registration

Prepare a draft for the human to inspect and discuss before it enters the
reusable library. If the host has review and registration controls, use the
unpublished draft location they accept. Otherwise use
`<project>/.chirality/workflow-drafts/<name>/WORKFLOW.md` only if it is outside
every workflow root the host reads, or choose another location outside those
roots. If no safe writable location is available, present the proposed files in
the conversation and hold registration until the accepted package can be
staged. Keep supporting files inside the draft package, and use ordinary files
and directories without symbolic or hard links. Do not write it to the registered location
yet. Tell the human where the draft is, so that they can read the instructions
and every included file, and present the complete proposed instructions and
resource inventory there or in the conversation; do not claim that it is
registered.

Invite feedback, keep revisions in the draft location, and wait for explicit
acceptance of the finished method; a changed draft requires another
inspection. A request to create a workflow is permission to prepare it, not a
substitute for reviewing the finished method.

For a new registration, publish the exact accepted draft. If the host offers a
control that creates a new destination without replacing an existing package,
direct the human to that control. Otherwise, where file writes are authorized,
create the destination folder with an operation that fails if an entry already
exists there, and copy the accepted files into that new folder, preserving
ordinary permissions including executable bits and omitting special permission
bits. If the destination exists or neither route is available, stop and take it
to the human. Keep the accepted files available for comparison through
read-back: compare the registered file inventory and contents with the accepted
draft, check that executable helpers remain executable, and check for symbolic
or hard links. Report any mismatch or unavailable check. Describe only controls
you have established the host has.

Use a distinct name to preserve an existing workflow. Revision of a registered method is a
separate explicit amendment, with its earlier version preserved and the exact
changes accepted before any replacement. Prepare the revision as a draft under
a new name and register it alongside the original; or, when the human
explicitly authorizes replacing the registered package, retain the prior
version outside discovery (for example, a dated copy outside both
`.chirality/workflows` and `.chirality/workflow-drafts`), then replace it with
the exact accepted draft through the available file tools, read it back as
above, and check discovery as
[Package and discover](#package-and-discover) describes. Do not automatically
execute the newly registered workflow.

## Package and discover

The package folder and frontmatter `name` must match: 1–64 lowercase letters or
digits in nonempty hyphen-separated segments. `WORKFLOW.md` starts with YAML
frontmatter delimited by complete `---` lines, containing that `name` and a
nonempty `description` that explains when to select the method. For
portability, keep `name` and `description` each on one line, quoting a value
when needed to keep it a YAML string. The Library accepts fuller YAML, and some
hosts read only single-line entries. The body needs no prescribed headings or exact prose template.

Optional `execution.json` uses `schema_version: 1` and `compatible_roles`, with
optional `tools` restrictions; consult the selected library's runtime contract
before adding it. Omitting it inherits compatibility; empty restriction lists
deny rather than grant capability. Metadata never proves host enforcement.
Optional resources must resolve inside the package; link them at the point of
use and load only what the stage needs. A draft for a project or personal
library contains no symbolic or hard links. In a library maintained directly as files, such as
the Library's bundled source, a symlink is tolerated only when its real path stays
inside the package, which the Library's index builder checks.

A flat Markdown document is not a discoverable package. For project and personal
libraries, after registration, check the host's workflow list or catalog if you
can read it. Refresh it if you have an established way to do so, and use the
path, source or identifier the host exposes to look for the package. Do not
claim a refresh or successful discovery without observing it: if you cannot
confirm discovery, say it is unverified. Give the human refresh and selection
steps where you have established them; a host may read a project's workflows
once and keep that list until it is restarted.

For an authorized Library bundled edit, present the exact candidate as a
committed proposal or pull-request diff; the Library's `.chirality/` is ignored by Git,
so a draft there is not a reviewable bundled candidate. Review the bundled edit under the Library's `AGENTS.md`; the PR is its change record.
Register the package in
`workflows/catalog.yaml` navigation, regenerate `workflows/index.json` with
`python3 tools/validation/build_workflow_index.py` from that source root, and
run `python3 -m pytest tools/validation/test_workflow_catalog.py`, updating its
navigation expectations when a group or tier changes. Central membership is a
library-maintenance choice, not a requirement for every new workflow. Use that
library's actual authoring rules; a generated index is derived from package
metadata, not a substitute for it.

## Check and return

Read the saved package back. Check metadata, name, resource containment, links,
and intended source identity, using available library validators where they
cover the check and reading the package where they do not. Walk through
a representative use, including a plausible failure or interruption, to check
that the inputs, outputs, decisions, and recovery are usable. Scale further
execution checks to the method; distinguish a walkthrough from a real run.

In the Library source tree, useful references are `workflows/README.md`,
`workflows/catalog.schema.json` and `tools/workflow_runtime/README.md`. Focused structural checks are
`python3 tools/validation/validate_workflow_metadata.py`, which checks the
folder `name`, the `description`, optional `execution.json`, and index
freshness but not links, and
`python3 tools/validation/build_workflow_index.py --check`, which also rejects
missing or escaping package files. Check links by reading. These are Library
source tools, not assumed App tools; use the selected host's actual validation
capabilities for project and personal libraries.

Return the saved absolute path and the host's workflow identity where
available, what was created or revised, how to select it again as far as
that is established, and what was verified. Distinguish package
validation, observed discovery, and evidence of successful reuse. Name any
remaining limitations, blockers, or rerun needs so another participant can
continue without reconstructing the conversation.
