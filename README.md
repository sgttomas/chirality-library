# Chirality

**Purposeful, accountable work with AI agents.**

Chirality is a body of principles and practice for turning agent capability into
work whose reasons and consequences people can still understand and correct. It
asks what should guide work shared between people and agents, and it supplies the
means to carry that work out: roles, methods, tools and artifacts, kept open to
revision as experience shows what serves the work and what does not.

[Website](https://chirality.ai) · [Program architecture](docs/SYSTEM_ARCHITECTURE.md) · [Thesis](docs/thesis/README.md) · [Research](docs/research/README.md) · [Books and reflection](docs/alignment-manual/README.md)

This repository is the Chirality **Library**: the shared roles, skills, tools
and publications the Chirality projects draw on. Chirality **Root**, a separate
private repository (`sgttomas/chirality`), measures how agents deliver work
across the Chirality projects and hosts shared services. Each project
governs contributions to it. Records written before 2026-11-05 call this
repository "Root".

<a id="the-shared-library"></a>
<a id="obtain-and-use-the-library"></a>

## Use the library

The library offers working methods and material for understanding and questioning
those methods. [Chirality in Practice](docs/alignment-manual/README.md#chirality-in-practice)
is a reflective book for people and agents, grounded in the thesis and
project experience. For a practical method, choose the
relevant role or skill below under your project's own instructions.

To contribute to this repository, use [Develop and contribute](#develop-and-contribute).
The steps below are for using library material in your own work or project.

### 1. Choose a version

Use the [latest published Chirality library edition](https://github.com/sgttomas/chirality-library/releases/latest).
Its release page provides the source download, checksum, change account and
limitations. Follow the release's tag to browse that edition on GitHub without
installing anything.

Published editions identify fixed source revisions. This README's relative links
open material in the version you are viewing: switch to the published tag or
use its downloaded archive to stay within that edition. Following `main` is an
explicit choice to use ongoing development. A merge or an old application release
is not a new library edition.

### 2. Choose what you need

| I want to… | Start here | How to use it |
| --- | --- | --- |
| Work on a project with my agent | [HELP_HUMAN](agents/AGENT_HELP_HUMAN.md) and the [skill guide](skills/README.md) | Give your agent the role, your actual problem and intended result; select a method as needed under your project's instructions. |
| Explore a question, reuse a worked example or change how we work | [Three ways to begin](skills/README.md#three-ways-to-begin) | Start with your own work. Use the [Framework matrix](skills/create-skill/resources/framework-matrix.md) if a different question would help. |
| Reflect on how the work is understood and carried out | [Chirality in Practice](docs/alignment-manual/README.md#chirality-in-practice) | Explore the book's reasons and cases; it is material for reflection, not another execution instruction set. |
| Learn the reasoning | [Thesis](docs/thesis/README.md) and [courses](docs/human-team-courses/README.md) | Read the foundations or follow the learning material for people. |
| Try extended agency in my own discipline | [Course I](docs/human-team-courses/extended-agency/course-01.md) and [teaching guide](docs/human-team-courses/extended-agency/instructor-guide.md) | Give both to an agent instructor. Bring a question you cannot quite specify, or start with the supplied exercise. These first readings accompany a [new Book excerpt for agents](docs/alignment-manual/README.md#first-readings-on-extended-agency). |
| Choose an agent's contribution | [Roles](agents/) | Read the relevant role: HELP_HUMAN, HELPS_HUMANS, WORKING_ITEMS or TASK. A session may also opt in to [INTERLOCUTOR](agents/AGENT_INTERLOCUTOR.md), a second opinion for the agent working with you. |
| Use a repeatable method | [Skill guide](skills/README.md) | Select a skill and retain its complete package and required resources. |
| Build a data application | [Design and specification](skills/data-app-spec/SKILL.md) and [build](skills/data-app-build/SKILL.md) | Start with a question about your data. Check what a result means and where its coverage ends before relying on it. |
| Investigate how an agent might notice a missing distinction | [Research](docs/research/README.md) · [Semantic matrices](docs/research/semantic-matrices/README.md) | Compare the expressions agents generated and examine what was lost in simplifying them. |
| Study the semantic lenses | [Preserved sources](preserved/workflows/README.md) | Examine the historical algebra, questions and examples. The earlier sequence needs inputs current setup does not create. |
| Run a library tool | [Skill resolver](tools/skill_runtime/README.md), [deliverable queries](tools/deliverables/README.md), or [tool registry](tools/REGISTRY.md) | Follow the selected tool's guide for commands, dependencies, outputs and limits. |

Read on GitHub, download the source archive from the release, or clone the
repository. Reading alone needs no Git installation. Tools have their own
prerequisites; the skill resolver selects instruction files and reports source
identity, but does not launch an agent or grant host permissions.

When copying material, keep its original relative paths, required resources and
applicable [license notices](LICENSE.md). Record the selected tag or full source
revision alongside your project's existing instructions or source record, and
mark local adaptations. You can use selected material without adopting the whole
library. Your project keeps its own authority and operating instructions;
the Library's `AGENTS.md` and execution rules govern work on this repository.

<a id="select-a-skill-in-v500"></a>

### Select a skill

Each method has one source under
[`skills/`](skills/README.md). Pick a method from the guide or the
[generated index](skills/index.json). Read its instructions and limits.
From the Library root with Python 3.12+ and PyYAML, try

```sh
python3 -B tools/skill_runtime/resolve_skill.py --root . --role WORKING_ITEMS \
  --skill project-setup --resource resources/current-project.md
```

This reads instructions. It makes no project changes. A structured brief
uses `Skill: project-setup`. To develop a new skill start with
[create-skill](skills/create-skill/SKILL.md). The earlier `Workflow:` selector,
workflow packages and legacy method readers have been removed. A T3 Code
Workflow is an executable program. The Library installs and starts none.

### 3. Stay informed

Choose whichever route suits you:

- **GitHub notifications:** sign in, open [this repository](https://github.com/sgttomas/chirality-library),
  select **Watch → Custom → Releases → Apply**. If you already watch it, the
  button may show your current notification setting. Delivery follows your
  [GitHub notification settings](https://github.com/settings/notifications).
- **Feed reader:** subscribe to the [releases Atom feed](https://github.com/sgttomas/chirality-library/releases.atom).
- **Check manually:** visit the [Releases page](https://github.com/sgttomas/chirality-library/releases)
  and read the edition's notes and source identity.

These routes announce repository releases; check the release subject for the
library edition you need. Notifications do not update your files or adopt changes.

<a id="inspect-changes-before-adopting-them"></a>

### 4. Decide whether to update

Keep using your selected edition until you choose to change it. Read the new
release notes, compare the material and resources your project uses with your
current basis, and address applicable dependencies or migration steps. Make and
check the update through your own change process. For an unpublished development
revision, use its merged PR description as the change account.

When adopting a Library release, or for an explicitly selected comparison of
adapted project instructions or skills, use
[Compare Library derivations](skills/compare-library-derivations/SKILL.md).
It distinguishes deliberate local adaptations. Use optional
[upstream metadata](docs/document-metadata.md#library-derivation) for documents
actually reconciled against the published edition. In skills, metadata
values are strings. Keep adoption decisions with the project.

GitHub's comparison view or `git diff` can show the differences. A failed comparison
is not “no change”; a path-limited comparison says nothing about other material.
Historical manual editions remain discoverable through the
[manual index](docs/alignment-manual/README.md).

<details>
<summary>Optional command-line discovery and comparison</summary>

List recent publications with the GitHub CLI:

```sh
gh release list --repo sgttomas/chirality-library --limit 20
```

An empty successful listing means no releases were returned; a failed query does
not establish absence. In an existing clone, fetch source references without
adopting their content, then compare available tags or full commits:

```sh
git fetch origin
git diff <old-basis> <candidate-basis> -- <selected-paths>
```

Polling can repeat these checks. Keep your interests and last examined basis
locally. Configure any scheduling or external delivery through your own operator
and authority. Adopt an update through your project's change process.

</details>

## Why Chirality

Chirality is the wider undertaking expressed through the library, App and
SWBPIPE projects. The library is one place where their experience can develop
shared understanding and means of working; each project retains its own
commitments and authority.

Every project should give the next one a better starting point. Often, the
understanding stays with the person who did the work, even when the finished
document survives.

Chirality makes more of that understanding available for reuse: the method, its
references, and the checks that help someone evaluate the result. Some work
becomes a reusable skill. Some leads to a purpose-built tool that no longer
needs an agent to run it.

## What it holds to

- **Useful work.** Work begins with something that matters, and its result is
  judged by its use in the world it serves.
- **Inspectable reasons.** Why a result looks the way it does, and what it rests
  on, stays available to the people who rely on it.
- **Understandable authority.** It is clear who may decide what, and agents act
  within the authority given to them.
- **A person who answers for the work.** Accountability, acceptance and reliance
  remain human acts.
- **Attention to consequences.** Review is proportionate to what depends on the
  result.

The particular mechanisms, such as roles, sequences of review and record formats,
are design choices in service of these commitments, and are revised when they no
longer serve them. The [thesis](docs/thesis/README.md) develops the argument.

## Built with Chirality

Applications built on these principles live in their own repositories, each with
its own instructions, releases and support:

- [Chirality App](https://github.com/sgttomas/chirality-app): a custom frontend for
  T3 Code and a standalone workspace for developing and trying skills. App
  selects its own Library inputs and makes its own releases.
- [SWBPIPE](https://github.com/sgttomas/SWBPIPE): an analysis-grade piping design
  engine and stress-model authoring environment.

App v3 and Runtime are frozen. Their sources remain in private Root
history at or before `05d96f3e11`. Access to that history cannot
reactivate development or verification.

## Develop and contribute

The [Library PRD](docs/PRD.md) defines the accepted library scope.
For agent-assisted work in this repository, start from [AGENTS.md](AGENTS.md).
To work on an application, use that application's repository and its instructions.

The Python tools run in place from a checkout. `pyproject.toml` declares their
dependencies. From the repository root in a Python 3.12 or newer virtual
environment, use `python3 -m pip install ".[all]"` for tests and the
data application checks. For reading editions, also install the
[renderer dependencies](docs/alignment-manual/requirements.txt).

### Contributions and changes

For a new or revised holding, identify the purpose, existing material,
exact source, responsible deliverable, destination, authorized edits
and checks. Name the decision, review and integration responsibilities
and the return route. [Define work](skills/define-work/SKILL.md) can
help complete a brief. Bring consumer requests and contributed candidates
to Library Agent 0 for clearance and the required content approval before
integration. Contributors decide their own product work and adoption.

Before editing, follow uses and required resources beyond the files you
expect to change. Keep published instructions in their maintained source
homes. Before a move or retirement verify removal authority and a
recoverable source. Identify the replacement or historical standing.
Distinguish guidance, a discoverable skill and proposed executable
coordination before saving. For skills, follow the
[package checks](skills/README.md#change-a-bundled-skill).
Regenerate consumed indexes from their sources. Never hand-edit a derived
catalog or manufacture a change when the generated bytes agree.

Use [bounded reconciliation](skills/bounded-reconciliation/SKILL.md)
to diagnose and correct a change under existing commitments. Follow
[scope change](skills/scope-change/SKILL.md) for amendments and
[scope of work](skills/scope-of-work/SKILL.md) for local contracts.
Use the [verification guide](tools/validation/README.md#verifying-a-library-change)
for review and qualification and the [consumer route](#obtain-and-use-the-library)
for edition selection and comparison.

### What to keep

Describe the change briefly in the PR. Keep only what has a concrete
consumer, acceptance requirement or recovery use. State a fact once
and link to it. Follow [document metadata](docs/document-metadata.md).
Remove repetition of code, put decidable constraints in types or checks
and explain the judgment that remains. Edit decisions where they govern.
Keep no parallel registers, receipts, notices, run records, accounts of
the work, recovery notes or handoff chains. Never hand-maintain derived
progress or lifecycle state.

### Recovery and cleanup

Start each session from current state. Recover the source revision,
usable result, checks, open conditions, next action and current authority
from the owning locality and actual review. Past work creates no
assignment. Establish the effect of an uncertain operation before retrying.

For exceptional custody, identify the holder, affected item, reserved
operation, mechanism, its limits and the conditions for release and
recovery. Keep the last checked-in material available to readers. Only
the authorized maintainer can resolve interrupted custody. Coordination
by agreement cannot exclude other writers. Before claiming a mechanism
enforces exclusion, exercise it and observe what it prevents. Hold any
operation requiring exclusion until that protection is demonstrated.

Whoever did the work cleans up [before finishing](AGENTS.md#before-you-finish),
whether it was integrated, reviewed or abandoned. Confirm which resources
are unused. Remove only the scratch, clones, downloads, build output,
worktrees and branches created or downloaded for that work, with the
temporary folders its tools made. Keep uncommitted and unpushed work and
what a review that is open or due, a named consumer or a recovery need still
uses, and report it. The delegating agent checks this for its children and
reviewers and removes what they could not.

Delete by full path, in a command of its own. If the path must use a shell
variable, write `"${VAR:?}/folder"`. That stops when the variable is empty,
but does not check that its value is right.

Remove worktrees and branches with Git, without forcing. Git refuses over
modified and untracked files, but does not warn about ignored files or
commits on no branch. Look for those first, from inside the worktree:

```sh
git status --short --ignored
git log --oneline HEAD --not --branches --remotes
git reflog
```

The log shows only commits that the worktree's current HEAD still reaches.
The reflog also lists commits the worktree was reset or moved away from, and
removing the worktree deletes that list. A branch deleted on the remote still
counts as present until a pruning fetch. Put a commit worth keeping on a
branch, and copy a file worth keeping out. If only your own disposable files
block the removal, delete those by full path and try again.

If the host or Git refuses a deletion, do not force it or move it into a
script or another tool. Rewrite it in the safer form the host asks for, or
leave the item and report it.

[Discuss changes](https://github.com/sgttomas/chirality-library/issues) · [Work with us](https://chirality.ai/contact)

## License

[MIT License](LICENSE.md), except where a component or project supplies its own licence. Copyright © 2026 Ryan Tufts.
