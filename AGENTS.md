---
name: chirality-library-standing
description: Carry Library work under its standing authority and boundaries.
metadata:
  kind: instruction
  surface: standing
---
# Chirality Library repository instructions

This repository owns the Chirality Library: the shared roles, skills, tools
and tool-use instructions its products and projects consume. Enter through the
[development entry](#chirality-library-development-entry) below.

<a id="library-and-root"></a>
**Library and Root.** This repository is the Chirality **Library**
(`sgttomas/chirality-library`): reference material for the whole Chirality
Project, namely the roles, skills, tools and publications used by Root, App,
SWBPIPE and other applications built for the App's agent harness. Chirality
**Root** is the separate private repository `sgttomas/chirality`.
Accepted commitments, decomposition and other records written before
2026-11-05 use "Root" for what is now the Library; read them that way.

## Where work happens

| Scope | Entry | Standing |
|---|---|---|
| Library: shared instructions, skills, tools and CI | [Development entry](#chirality-library-development-entry) | Work as steered |
| Root: measures and improves agent delivery across projects; hosts shared services | Private `sgttomas/chirality` | Its own instructions; its Agent 0 and agents working under its assignment may change files here within owner-authorised work, through a PR under these instructions; may open owner-approved issues |
| App v4: independent project | [chirality-app](https://github.com/sgttomas/chirality-app) | Consult its local instructions |
| SWBPIPE: independent project | [SWBPIPE](https://github.com/sgttomas/SWBPIPE) | Consult its local instructions |
| App v3, Runtime | Archived in the private `sgttomas/chirality` Git history (at or before `05d96f3e11`) | Frozen; no development or verification without explicit reactivation |

## How the work is organised

The [division of work](execution/_Decomposition/PROJECT_DECOMP.md#8-deliverables-and-formation-obligations)
identifies who answers for each contribution. The [deliverable register](execution/_Decomposition/Deliverables.csv)
gives its numeric identity, scope items, objectives and expected outputs.
Each deliverable has a locality, `execution/PKG-nn/DEL-nn-nn/`, holding only its
scope of work (`ScopeOfWork.md`: what the part must achieve, under what
conditions, and what would show it adequate) and its needs and code paths
(`deliverable.yaml`); code, tests, schemas, fixtures and validation references
live in the project's code locations, outside `execution/`. The scope leads: where code and scope disagree, the
difference is work to do or a finding to report.

From a purpose, find the part in the register, open its scope, then check its
declared inputs and consumers with `<query> neighborhood DEL-nn-nn`. From a
change, ask which deliverables it bears on: `<query> touches main...HEAD`.
`<query>` is `python3 -m tools.deliverables --project .`, run from the repository root of
this checkout with Python 3, PyYAML, Git and a resolvable `HEAD`; the
[query guide](tools/deliverables/README.md) gives the other queries. Read the scope and its needs, then the code. A query that
fails is not an empty answer: read the files and say the check was
unavailable.

Before a pull request merges, whoever did the work reconciles it with each
scope, need and code path that `<query> touches main...HEAD` shows it bears on
(method: `bounded-reconciliation`), making the warranted edits within their
authority in the same pull request; whoever integrates checks that they agree.

A changed commitment or criterion is the owner's unless an explicit delegation
covers it. If a criterion looks wrong, cannot be met or no longer serves its
purpose, say what you found and what you would change; without such a
delegation the correction goes to the owner. Never weaken its check, build
around it or present an unmet criterion as passed. Carry on with what it does
not affect; the other criteria stay in force. Take an assumption you were given that proves false, and its
consequence, to whoever integrates your work.

## How agents are organised

Agent 0 (role `HELP_HUMAN`) holds the whole project with the owner; where the
owner works with one agent and no other holds that perspective, that agent
does, whatever role it entered through. A Type 1 (`WORKING_ITEMS` or
`HELPS_HUMANS`) holds one undertaking in a thread of its own, at Agent 0's
level. A Type 2 (`TASK` or `INTERLOCUTOR`) has one bounded assignment as a
child of the agent that delegated it, reports back to it and starts no agent. Agent 0 and a
Type 1 may start a Type 1 in a new thread or delegate to Type 2 agents. If the
host cannot start a thread, Agent 0 tells the owner and does not run a Type 1
as a child. Models and effort come from the owner's steering for the session,
never from a file.

Read your role text once, before you start, in the selected Library:
`agents/AGENT_<ROLE>.md`. An assignment gives the role to load, what is wanted
and why, what it rests on, what may be read and written, who integrates the
result, how it will be reviewed, which choices are not the assignee's, and how
to reach the assigner. A return links its evidence, including the reviewed
head for a pull request; the assigner checks it against the artifacts and
reads the assignee's session only when a return is missing or disagrees with
them. Whoever owns a result owns its repair. When the owner's steering changes
an undertaking's scope or how it fits with other work, a Type 1 tells Agent 0
and whoever integrates the affected work.

No agent approves its own work. Every pull request is reviewed before it
merges; the only exception is the one the project's verification rules state
for ordinary within-boundary code pull requests under an owner-accepted gate.
The owner's steering says how many reviewers. Each review uses a fresh agent
that did not write the work, examines the artifacts and what governs them
directly and not the author's account, builds and runs the code where
practical, and says what it read and what it did not. A blocking finding is a
failing check, a reproduction (or trial-by-use miss), or a named written
acceptance criterion or contract requirement that is unmet; anything else is a
note the integrator may drop, and a reproduced defect lands as a check. One
round is normal. When blocking findings require repair, at most one second
check runs, by a fresh agent given the findings and the repair, and re-runs
only what failed, including any landed defect check. Stop at two rounds: the integrator then
decides what is unresolved within its authority, and that waives no required
check or reserved choice. For an instruction or skill change that claims
agents will act differently, normal evidence by use is a blind trial alongside
review, commissioned by the author or reviewer: a fresh agent tries it on a
representative case without the author's conclusions. Removing redundant text
needs no trial.

The INTERLOCUTOR is a second opinion for Agent 0 on a consequential decision,
in a session the owner opts in. Agent 0 keeps the same one as its child
through the session, continued by message, brings it a proposal while its
advice can still change it, and carries on with unaffected work while it
answers. It is not consulted on pull requests or in review rounds. Agent 0
keeps the decision: the advice needs no sign-off, changes no reserved choice,
hold or required check, and does not replace independent review.

## Roles and skills

The Library is its own source and selects no edition: here the selected
Library is this repository at the revision checked out, and each role text is
read from its `agents/`. Roles, methods and limits come from these repository
files, never from host-side agent definitions, harness configuration or
instruction files kept outside the repository. Holding Agent 0's
responsibilities, or any role, grants no additional host permissions. Other
role and skill bodies are on demand. An assignment refers only to
repository files and host facts. Scratch space holds evidence, outputs and
logs, never instructions.

Methods are indexed in `skills/index.json`. Load only a selected method and
the resources needed for the stage in hand. Select with `Skill: <name>` or a source-qualified identity.
Retain the selected origin and expose collisions rather than silently switching.
Before creating or revising a reusable skill, follow `create-skill`.

## Coordination between projects

Session routes are ephemeral; find current sessions by listing T3 threads.

The Chirality Library (`sgttomas/chirality-library`), Chirality Root (private
`sgttomas/chirality`), App v4 (`sgttomas/chirality-app`) and SWBPIPE
(`sgttomas/SWBPIPE`) each have one top-level Agent 0, working in its own
T3 Code session. When work here needs Root, App v4 or SWBPIPE, such as a shared interface, a
library change a consumer will adopt, a defect found in the other project, or a
shared release gate, this project's Agent 0 messages that project's Agent 0
directly in T3 Code. Read the recipient's session first to confirm that it is
that project's current Agent 0; a retired session is not a route.

A message states what is needed, the revision and files it concerns, and
whether it blocks the sender. The recipient decides and acts within its own
repository and authority. A message carries no owner authority and changes
nothing in another repository. Record an agreed decision by editing the
governing text in the repository that owns it, and take reserved choices to the
owner. Do not message a project the work does not affect. Root may also open a
GitHub issue here for an owner-approved finding; this project decides how to
act on it, as with a message.

## Working cycle

[How the work is organised](#how-the-work-is-organised) gives the way from a
purpose to a scope, and when a scope, a need or a criterion is corrected or
taken to the owner; the [scope method](skills/scope-of-work/SKILL.md#what-a-scope-says)
says what a scope's six parts hold. Describe the change at a high level in the
PR. The session ends there and discovery starts anew next session.

Use one coordinator for a shared result and disjoint concurrent writes. The
implementation owner carries the cycle into assignments; Agent 0 checks that
the result and declarations agree. Apply already-authorized decisions without
asking again.

Once integrated, delete the worktrees, branches, build output and scratch this
work created, unless an open review, named consumer or recovery need still uses
them. The agent that delegated a child or reviewer is responsible for removing
that agent's worktree and scratch under this rule, once it has confirmed they
are no longer in use: a returned agent has no one else to do it.

## Holding changes and recovery

Before relocating or retiring a holding, inspect relevant uses and establish its
replacement or historical standing, recoverable source and removal authority.
Resume from actual work/operation state and current authority, not history alone.
Silence or elapsed time grants no right to discard work. Procedural coordination
is not enforced exclusion. For interrupted work or exceptional custody, establish
the usable result, open conditions, holder and authorized release/recovery.

# Chirality Library development entry

The [accepted PRD](docs/PRD.md) defines the Library's commitments. The
[accepted decomposition](execution/_Decomposition/_LATEST_ACCEPTED.md)
locates the allocated work. Before choosing software work, use the
[product structure](execution/PRODUCT_STRUCTURE.md) to identify the
affected modules, their interfaces and the order of changes to shared files.
Keep that structure current with the code. Moving a module to a different
steward package requires a scope amendment.

The Library has published editions and continues maintenance under new steering.
Continue from actual code, Git and PR state rather than treating earlier gate
decisions, accepted allocation or prepared paths as a current backlog or
fulfilled result.

## Locate the selected work

[How the work is organised](#how-the-work-is-organised) gives the two ways in
and the queries. State the question and source revision. Search relevant
files by purpose, follow references to the owning text and compare what
the declarations say with actual use. Identify the search bounds and
what went unexamined. Distinguish declared needs, inferred relationships
and unresolved sources. Continue unaffected work. For changes to this entry,
begin with
the [discovery scope](execution/PKG-01/DEL-01-01/ScopeOfWork.md); from the
repository root,

```sh
python3 -m tools.deliverables --project . neighborhood DEL-01-01
```

shows its declared inputs and the deliverables that consume it.

## Deliverables and records

Keep check pointers accurate, as code paths are.

Never rewrite frozen snapshots
or accepted evidence. State a fact once and link to it. Use
[document metadata](docs/document-metadata.md) for maintained Markdown headers.
The Library maintains its published instruction documents in their Library
source homes. Never hand-maintain derived progress or lifecycle state.

Produce the work and the minimum information needed to review, use or recover
it. A record needs a concrete consumer, acceptance requirement or recovery need.
Sort prose claims three ways: delete what merely repeats the code, move what
can be enforced into types, linters or checks and delete the prose, and keep
only real judgment or meaning (intent, scopes, product structure) short.
Save no memories; durable knowledge lives in Chirality.
Quote the owner's words for reserved decisions in the PR. Lead owner updates with the result or decision needed.
Use plain prose with spaced identifiers in assignments and messages to other agents.
Decisions edit the text they govern, not append registers. No receipts, notices, run records, accounts of
the work, recovery notes or handoff chains.

## Verification and authority

A pull request is the record of a change, not the quality gate; nothing at
merge requires running a test suite. Verification stays proportionate to
consequence, and content, executable behaviour and consumer-interface claims
stay apart:

- Routine, reversible changes: inspect or exercise the result.
- Ordinary implementation: run a focused check.
- High-consequence changes: run targeted regression checks, and have an
  independent reviewer run the decisive comparison itself at the reviewed
  commit rather than relying on the author's record.
- Releases: check the actual product through heavy qualification on the
  release candidate; release remains an owner act.

High-consequence changes here are judged by effect, not file location, and
include changes affecting: numerical meaning; persistence or destructive file
operations (such as scaffolding preservation or archive extraction);
permissions, standing authority or shared role meaning; credential, boundary
or leak scanners; consumer-consumed interfaces or schemas (`deliverable.yaml`,
query JSON, resolver output, `catalog.yaml`, `index.json`); and publication
or release tooling.

Before a pull request merges, three things apply:

1. **One required short hosted check (`harness`).** Safety scans run on every
   change (credentials, escaping links, conflict markers, declarative
   execution boundary, and structural, metadata and instruction validators),
   plus Python comment checks, lint and compilation on the
   [code route](tools/software_workflow/select_pr_route.py). Skill text and
   metadata alone take the document route. Code and CI workflows take the
   code route. No product or tool test suite runs on pull requests.
2. **Evidence by use.** The author exercises what the change bears on locally
   at the head commit and records in the pull request that commit, the
   commands and what they showed, in a form safe to publish. Private evidence
   stays out of the pull request and out of this public repository, and is
   kept where the reviewer can read it until merge. Writing tests along the
   way is fine.
3. **Independent review.** Every pull request is reviewed before merge as
   [How agents are organised](#how-agents-are-organised) sets out, with the
   reviewer running the decisive comparison itself at the reviewed commit for
   any high-consequence change. For an interface change, that review
   examines what the [interface register](execution/PRODUCT_STRUCTURE.md#interface-register)
   says must hold across the change.

After a merge, `harness` runs again on every push to `main`. The full suite
(`python3 tools/run_affected_tests.py --all` with the repository validators)
runs on `main` every night (skipped only when the most recently finished full
run passed at `main`'s current head) and on Agent 0's dispatch after a batch
of merges. A run of either that does not pass (fails, is cancelled or times
out) opens or updates an issue labelled `nightly`.

Heavy qualification runs once for the release candidate, not for each pull
request: the release-candidate archive build, extraction and test run, the
alignment-manual HTML render check, and release-candidate named-consumer
compatibility probes under [DEL-05-01](execution/PKG-05/DEL-05-01/ScopeOfWork.md).
Change-specific evidence a deliverable scope requires still applies to the
pull request that changes that material: in particular, under
[DEL-05-01](execution/PKG-05/DEL-05-01/ScopeOfWork.md) REQ-002, a change that
affects the material a named consumer interface consumes is examined with the
consumer's maintained reader or fixtures at that change, and an incompatible
change stays held until a supported path or coordinated adapter exists.

Never change an expected result merely to silence a failure. Every required
check names in one line what it holds (a criterion, an Interface invariant, a
boundary rule, or a fixed defect), so a failure identifies the broken rule; a
check that can name none is removed (under the owner's authority where it
changes required checks). Reuse applicable
passing evidence; repeat checks when a change or unresolved concern warrants
it, not because work moved between agents or into a PR. Report missing
evidence as unverified; neither a test count nor a merge stands for
completion.

Changes to commitments or acceptance criteria, releases, risk acceptance,
explicit holds, and changes to repository settings, branch protections or
required checks are reserved for the owner, subject to applicable, unrevoked
owner delegations recorded in these instructions, within their scope and
conditions; none is recorded here now. Present an unresolved reserved choice
with its consequence. Otherwise continue authorized work; uncertainty alone
does not require another approval. Keep credentials and private data out of
this public repository. Required credential checks still apply. When an owner
instruction overrides a standing rule, note the exception in the PR and ask
once whether the standing rule should change.

### Standing Git grant

For `sgttomas/chirality-library` only, agents may commit, push, open, update and merge PRs
within authorized work after the verification above and required checks pass on
the exact head. The Agent 0 of the session that opened a PR, directly or
through agents working under its assignment, merges it after the review its change requires and with
required checks green on the exact head. Agents working under that Agent 0's assignment report a PR ready to
merge and wait for that Agent 0 to merge it. A Type 1 the owner started
directly reports its PR ready to this project's Agent 0; where the owner works
with it alone and no Agent 0 holds the project, it holds that perspective and
merges under this grant. Explicit holds and reserved decisions
apply. This grant excludes
protection bypasses, history rewrites, force pushes, permission changes and
releases. Use ordinary Git judgment under the undertaking and these conventions:
`main` is the integration branch; task branches use an author prefix such as
`codex/` or `claude/`. Use a merge commit unless the PR or owning undertaking
selects another strategy within its authority. Preserve unrelated work, stage
only the intended change and retain truthful authorship. Use the host-prepared
checkout when supplied; otherwise isolate only when requested or overlap/risk
warrants it. Inspect the actual diff and affected checks before publishing and
verify the source head before integration. Host permissions still bound every
operation; repository authority cannot expand them.

**A failing `main` comes first.** This rule binds both merging and arming
auto-merge. Before either, Agent 0 reads open `nightly` failure issues and
the latest runs of `main`; the absence of an issue does not show that `main`
passed. If `main` is failing, Agent 0 disarms pull requests already armed and
has the failure repaired or the cause reverted before merging or arming
anything else; the repairing pull request may merge.

**Conflicts and overlap.** Agent 0 merges, arms auto-merge, decides landing
order and assigns conflict repair. A pull request that Git merges cleanly is
not updated and re-run merely because another pull request touched the same
file. Exception: where a merge to `main` since the pull request's base touched
the same high-consequence area, the pull request takes `main` and its
independent reviewer repeats the decisive comparison before Agent 0 merges it
or arms auto-merge, and the later of two such pull requests stays unarmed
until the earlier has landed and that update and repeated comparison are
complete.

## Maintain holdings and receive contributions

A consumer request or contributed candidate enters through Library Agent 0.
Establish its purpose, exact source basis, owning locality, affected uses,
bounded writes, decision and review rights, checks and supported return route.
Obtain the required Library content approval before integration. The
contributing project owns its adoption and product work.

Before changing a holding, inspect the uses and required resources the change
affects. Follow the [package checks](skills/README.md#change-a-bundled-skill) for a skill edit.
Regenerate and check consumed indexes when their owning sources
change; do not hand-edit derived catalogs or invent an index change when
generated bytes stay the same.

The [reconciliation method](skills/bounded-reconciliation/SKILL.md)
compares results under commitments; [reflect-on-work](skills/reflect-on-work/SKILL.md)
examines whether that basis or practice still serves the purpose. When a finding
calls purpose, commitments, explanatory framing or the chosen practice into
question, use reflection with the human and Agent 0.

## Examine, publish and coordinate adoption

`harness` supplies the required short hosted check on pull requests and on
pushes to `main`; `tools/run_affected_tests.py` selects tool suites for local
focused runs and runs `--all` in the nightly and dispatched full suite on
`main`. The [skill guide](skills/README.md) covers metadata and index
checks.

Integration on `main`, publication of an edition and a consumer's adoption are
separate decisions. The [consumer route](README.md#obtain-and-use-the-library)
explains obtaining, source selection, update inspection and release notifications;
[DEL-05-01](execution/PKG-05/DEL-05-01/ScopeOfWork.md) owns
publication preparation. A consumer records its selected revision;
merging a change here does not update that selection.
Acceptance and release remain owner acts; no publication follows automatically
from the working cycle.
