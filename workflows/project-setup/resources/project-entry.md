---
name: project-entry
description: Establish a project's bootstrap, standing instructions and operating entry.
metadata:
  kind: instruction
  surface: reference
---
# Project entry and standing instructions

A Chirality project repository gives its agents one predictable route in. The
same few surfaces answer the same questions in every project, so an agent, the
owner or another project's Agent 0 can orient without learning a new layout.

Use this convention when standing up a project, revising its entry or standing
instructions, or reviewing its entry arrangement. Preserve a project's accepted
layout until its own authority changes it. Adapt the suggested arrangement to
that project's purpose and accepted basis.

## The surfaces

| Surface | Question it answers | Changes |
| --- | --- | --- |
| `init-prompt.md` | Who am I here, and where do I go next? | Rarely |
| `AGENTS.md` (with `CLAUDE.md` = `@AGENTS.md`) | What authority, boundaries and standing rules apply, what is the current course, and how do I find and carry work? | When authority, a standing rule, the course or the phase changes |
| `docs/` | What is the product meant to be? (PRD and companions) | Through the project's commitment process |
| `execution/` | What is each part of the product, and what must it achieve? (`PKG-nn/DEL-nn-nn/`, `_Decomposition/`) | When the product's definition changes |
| `tools/`, `workflows/` | What mechanical checks and local methods exist? | With the tool or method |

The first two are the instruction entry layer: how an agent enters and keeps
operating. There is no `init/` folder and no `loop/LOOP_INIT.md`. The next two
say what the product is; the last row is what an agent works with.

Choose working and delivery formats for the intended editing, review and
consuming tools. Markdown and structured text can remain the maintained editable
sources; use a native office format where its required behavior or the recipient’s
needs warrant it. Identify the owning source and generated views so edits have a
clear home. The project-entry convention does not prescribe a deliverable file
format.

## `init-prompt.md`

A short, reusable prompt the owner sends to start an Agent 0 session. It:

1. resolves `REPO_ROOT` (`git rev-parse --show-toplevel`) and verifies the
   checkout's identity (`owner/repo`);
2. checks local state and refreshes the default branch without disturbing the
   current branch or local work, using an explicit refspec so single-branch
   clones still update `origin/<default>` and gating comparisons on a
   successful fetch so an offline checkout never compares against a stale
   cached ref:

   ```sh
   git -C "{REPO_ROOT}" status --short --branch
   git -C "{REPO_ROOT}" rev-parse HEAD
   git -C "{REPO_ROOT}" fetch origin refs/heads/main:refs/remotes/origin/main &&
     git -C "{REPO_ROOT}" rev-parse origin/main &&
     git -C "{REPO_ROOT}" rev-list --left-right --count HEAD...origin/main &&
     git -C "{REPO_ROOT}" diff --stat HEAD origin/main -- init-prompt.md AGENTS.md docs/PRD.md README.md
   ```

   (Adapt `main` and the startup document list to the project.) Counts are
   ahead and behind, in that order. After a successful fetch, when the
   checkout is off the default branch and a local default branch exists, also
   compare it with `git -C "{REPO_ROOT}" rev-list --left-right --count main...origin/main`.
   Report any difference or failed check before relying on local instructions.
   A deliberately older task branch can be right; a silently stale checkout is
   not;
3. reads the project's startup documents at its accepted project revision —
   for a consumer project, typically the fetched `origin/<default>` via
   `git -C "{REPO_ROOT}" show <revision>:<path>` (including `init-prompt.md`
   when it differs locally), or local `HEAD` with currency reported as
   unverified if the fetch fails; when maintaining the Library itself, the
   checked-out revision remains the selected Library and any startup document
   that differs from `origin/main` is inspected with
   `git -C "{REPO_ROOT}" show origin/main:<path>` and reported before relying
   on the local copy;
4. resolves the selected Library source and revision named in that project's
   `AGENTS.md` (whether a pinned published edition or commit, a tracked line,
   or this repository's own checked-out revision when maintaining the Library),
   locates and verifies that selected source as `AGENTS.md` specifies (such as
   an extracted release archive or checkout at that exact revision — never
   silently substituting a different revision; if the selected source is
   unavailable offline, report it unavailable rather than substituting another
   edition), and reads the entry role (`agents/AGENT_HELP_HUMAN.md`) there,
   loading other role and workflow instructions from that same Library source
   on demand;
5. names the role and capacity (`HELP_HUMAN` as Agent 0 for this project);
6. ends: “Orient. Briefly report the project revision used (and the resolved
   Library source and revision, or any unavailable verification), your
   understanding of the current basis and boundaries, and — where hosting
   queries are available — any open pull requests and issues (especially those
   labelled `nightly`) and the latest default-branch check and nightly results
   with the commit each covered (reporting unavailable queries as unavailable,
   not empty). Await the owner's steering.”

A project may add its own report subject, such as the Library's consumers or
what is shipped versus proposed where a forward-looking PRD exists. A project
working toward a release target also asks the first report for the path from
the current state to that target, any independent lanes it would open, and what
it needs from the owner to keep the work moving: decisions, credentials and
host conditions.

Keep the prompt free of current status. The owner sends the prompt, then sends
steering separately.

## `AGENTS.md`: standing authority and boundaries

`AGENTS.md` holds standing authority and the route into the work. The way these
projects organise work and agents is the same in every project, and an agent
does not find it unaided, so every project's file carries the same two
[common passages](#the-common-passages) near the top. Use this order of
sections, adapting the other headings to the project's accepted instructions
and existing links:

1. **Identity and course.** "This repository owns *X*", the accepted PRD and
   decomposition, and the current standing in a sentence, such as a release
   target linked to where it is defined. Where a product has a forward-looking
   PRD, distinguish shipped behaviour from proposed direction, check the
   decomposition's PRD revision before planning new work, and never infer
   delivery or authorisation from intentions or experiments. *(Local.)*
2. **Where things are.** A short map of local surfaces when the layout is not
   self-evident. *(Local, optional.)*
3. **Posture for this phase.** *(A selected [posture](#posture-for-the-phase),
   or none; local slots.)*
4. **How the work is organised.** *(Common passage; local slots.)*
5. **How agents are organised.** *(Common passage.)*
6. **The selected Library and methods.** *(Shared text, local selection.)*
7. **Coordination between projects.** One Agent 0 per project, messaging in
   T3 Code, and what a message does and does not carry. *(Shared text.)*
8. **Root relationship.** What Root may and may not do in this repository.
   *(Shared text; Root states the reverse side in its own file.)*
9. **Verification and authority.** *(Shared rules and tiers; local checks,
   high-consequence list, grants, delegations and reservations.)*
10. **Standing Git grant and Git conventions.** *(Scoped to this repository.)*
11. **What the repository keeps.** *(Shared text.)*
12. **Local boundaries.** Holds, private data, IP, hardware, release
    reservations and other limits that apply only here. *(Local.)*

A local rule stays beside the action it governs; it is not moved under one
"local" heading. Anything distinctive in how work is carried in a project, such
as platform lanes or a publication route, stays with the section it bears on.

### The common passages

The two passages are the same words in every project, and they are short on
purpose: each sentence is a judgment an agent acts on that no role text,
method or check already carries. A project fills the named local slots, adds
the opening sentence described below where it applies, and changes nothing
else. A change to the wording is made here first and adopted
by each project deliberately; no check enforces byte-equality.

Copy everything inside the fence below. The slots are the two bracketed
`[LOCAL: ...]` entries, both in the first passage:

- **The list of deliverables**, in the first sentence: where this project
  lists its deliverables, such as a deliverable register, or its decomposition
  where it keeps no register. "That list" in the second paragraph refers to it.
- **The query**, in the second paragraph: what `<query>` is in this project
  and what it needs to run, ending with a full stop.

A project with no accepted decomposition, or between two, opens the first
passage with one sentence saying when the section begins to apply, so that no
agent reconciles against a decomposition that is not current.

The second passage has no slot. The Library is its own source and selects no
edition; its file keeps the passage as written and says so in the section that
follows it.

````markdown
## How the work is organised

The decomposition names the packages and deliverables, listed in
[LOCAL: where this project lists its deliverables]. Each deliverable has a
locality, `execution/PKG-nn/DEL-nn-nn/`, holding only its
scope of work (`ScopeOfWork.md`: what the part must achieve, under what
conditions, and what would show it adequate) and its needs and code paths
(`deliverable.yaml`); code, tests, schemas, fixtures and validation references
live in the project's code locations, outside `execution/`. The scope leads: where code and scope disagree, the
difference is work to do or a finding to report.

From a purpose, find the part in that list, open its scope, then check its
declared inputs and consumers with `<query> neighborhood DEL-nn-nn`. From a
change, ask which deliverables it bears on: `<query> touches main...HEAD`.
`<query>` is [LOCAL: the query and what it needs] Read the scope and its needs, then the code. A query that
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
check or reserved choice. For an instruction or workflow change that claims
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
````

### Posture for the phase

What changes as a project moves between phases is posture and authority, not
how the work or the agents are organised. A project selects one posture, or
none, and replaces the section whole when its phase changes.

#### Finishing toward a target

The posture is reusable; the grant is not. A project selects this posture
only where its owner has delegated the decisions it describes for that project, and it inserts
that grant itself, in the owner's words, with the project it covers. An agent does
not select it by copying another project's grant.

```markdown
## Posture for this phase: finishing toward [LOCAL: the target]

[LOCAL: one sentence on where the product stands, linked to where the target
is defined.]

[LOCAL: the owner's grant for this project, in the owner's words, and the
project it covers.]

What that means here, within the extent, conditions and reservations of that
grant, including any limit on passing those decisions on:

- Decisions follow perspective. Agent 0 decides what the target needs,
  including changes to scopes, criteria and holds, and records each decision
  by changing the text it governs. A Type 1 decides how the work within the
  locality of its assignment is done, and takes to Agent 0 a changed
  commitment, criterion or hold and whatever reaches beyond that locality. A
  Type 2 uses its judgment within its bounded assignment and does not change objectives,
  commitments or holds.
- Before deciding, look for the owner's intention in the PRD, the scopes and
  the product itself. Where it is not there, ask the owner about the
  intention, not for the decision.
- Each pull request says what was decided and why, so that the owner can
  reverse a decision without having been asked first.
- Where a scope still names the owner as the decider of a matter this grant
  transfers, the grant settles who may decide. The record names the agent
  that decided, never the owner, and a criterion that requires the owner as
  actor is corrected in its scope, with its review, before it is relied on.
- The delegation transfers project decisions. It does not supply the evidence
  a hold waits on, perform an act that belongs to another person, or reach
  resources outside the undertaking. Verification, required checks and
  independent review are unchanged, and an expected value is changed only on
  independent grounds, never to fit the implementation.
- These stay the owner's: publishing a release; licence, legal and
  professional sign-off; spending money; credentials; repository protections
  and settings. So does the verdict on the product: [LOCAL: the owner's test
  and what follows from it, such as the use cases and the owner's yes or no,
  or replacing an earlier version].
```

#### Pruning and honing

```markdown
## Posture for this phase: pruning and honing

Development is paused. The work is to remove what is wrong, misleading or
distracting, and to state the goals clearly, before the next target is set.

- Every change names, in one line, the concrete problem it removes for the
  reader of that file. A pointer that resolves is legitimate navigation.
- A removal is proposed first, as a class with examples and what refers to
  it, and made once the owner agrees.
- Work proceeds in small units, each independently reviewed and shown to the
  owner before it widens.
- Development does not resume under this posture.
```

### Rules and grants

A rule in `AGENTS.md` states what applies and why, and stands on its own: no
approval quotes, dates or decision labels beside it. The owner's exact words
are kept only where they are the grant itself and define its extent or
conditions, as with a Git grant or a delegation of decisions. Every grant says
in plain terms who may do what, in which repository or undertaking, and under
which conditions and reservations. Removing a quote changes no one's authority
to change the rule. Shortening a grant never drops a condition: the conditions are
the grant.

### Shared text

This resource is the single source of shared wording for project `AGENTS.md`
and `init-prompt.md`, including the Library's own entry documents. Record an optional reconciliation basis using
[document metadata](../../../docs/document-metadata.md#library-derivation)
after the corresponding comparison has been completed.

Preserve source identity and relied-on section anchors when adapting names,
scope and arrangement. Apply grants, delegations and reservations from the
project's own instructions. Submit shared-wording changes through Library
review and coordinate adoption with each affected project's Agent 0. Follow the
[consumer route](../../../README.md#obtain-and-use-the-library) and
[Discovery and reliance](../../../docs/alignment-manual/README.md#discovery-and-reliance)
for adoption and source distinctions.

The common passages say how work and agents are organised, what an assignment
names, how review runs, which role text each relationship loads, when a result
is reconciled with its scope and needs, and when a criterion is taken to the
owner. The text below covers the rest and repeats none of it.

- **The selected Library and methods.** The Library location on this workspace and,
  elsewhere, an owner-selected checkout or release archive of
  `sgttomas/chirality-library`. Identify the Library edition or tracked line the
  project relies on and record the resolved revision with dependent results.
  Choose pinning or tracking under the project's authority; a checkout path alone
  identifies neither. Resolve shared `agents/` and `workflows/` paths against
  the selected source; load other roles and methods on demand. Use
  `workflows/index.json` to select methods and `create-workflow` before
  authoring a reusable method. Retain source identity and expose collisions. Roles grant no
  host permissions. An assignment refers only to repository files and host
  facts. Use plain prose with spaced identifiers in assignments and messages
  to other agents. Lead owner updates with the result or decision needed.
- **Coordination between projects.** Each project has one top-level Agent 0 in
  its own T3 Code session. When work needs another project, this Agent 0
  messages that one directly, after reading its session to confirm it is
  current. A message states the need, the revision and files, and whether it
  blocks. The recipient decides within its own authority; a message carries no
  owner authority and changes nothing elsewhere. Agreed decisions are recorded
  by editing the governing text where it lives; reserved choices go to the
  owner. Do not message a project the work does not affect.
- **Root relationship.** Root reads session telemetry read-only, segregated by
  repository: session metadata in any repository, to attribute sessions, and
  message and tool content only for the repositories a query selects, leaving
  out a session that spans several repositories unless the owner selects it by
  name. The owner reviews every finding before it reaches this project. Root's Agent 0 and agents working under its assignment may change
  this project's files within work the owner has authorised, through a PR here
  under these instructions, this project's checks and its Git grant, and tell
  this project's Agent 0. What Root writes in a public repository is cleared
  for publication first. Root may also open an issue for an owner-approved
  finding cleared for publication. This project's Agent 0 runs its routine
  deliverable checks under the project's own verification rules.
- **Verification and authority.** Verification is proportionate: routine
  reversible changes are inspected or exercised; ordinary implementation gets a
  focused check; high-consequence changes (judged by effect, not file location)
  get targeted regression checks and an independent reviewer who runs the
  decisive comparison itself at the reviewed commit rather than relying on the
  author's record (where a deterministic comparison runs in a gate-active
  project's required gate, the reviewer verifies what the gate does not cover).
  Never change an expected result merely to silence a failure. Every required
  check names in one line what it holds (a criterion, an Interface invariant, a
  boundary rule, or a fixed defect), so a failure identifies the broken rule; a
  check that can name none is removed (under the owner's authority where it
  changes required checks).
  Before a pull request merges, three things apply under one gate-conditioned
  rule:
  - *Default (until a fast pull-request gate passes its adversarial gate-attack
    suite and is accepted by the owner):* a pull request is the record of a
    change, not the quality gate, and nothing at merge requires running a full
    test suite. Before merge: (1) one required short hosted check — safety
    scans on every change (credentials, escaping links, conflict markers,
    declarative execution boundary, structural/metadata/instruction
    validators), plus lint and syntax or compile check for code or workflow
    changes, with no full product test suite on pull requests and only scans
    and structural checks on a document-only change; (2) evidence by use — the
    author exercises what the change bears on locally at the head commit and
    records that commit, the commands and what they showed in the pull request
    in a form safe to publish (private evidence stays out of the pull request
    and any public repository, kept where the reviewer can read it until merge;
    writing tests along the way is fine); and (3) independent review of every
    pull request as stated in the common passage.
  - *Gate-active software projects:* once the fast pull-request gate defined in
    [software activation](software-activation.md#the-pull-request-gate-and-diff-routing)
    exists, passes its permanent adversarial gate-attack suite (with published
    Interfaces in `HighConsequence: no` Modules mechanically mapped or held for
    review), and is accepted by the owner (with its `HighConsequence` Module
    flags and any change to branch protections, required checks or Git grant),
    fast build-graph-selected pull-request checks (guardrails, comment/hygiene
    lints, boundary check, warrant check, targeted/property tests, changed-line
    coverage, diff-scoped mutation where within budget, and thin-path user
    evidence) **are** the merge gate for code pull requests. Ordinary
    within-boundary code pull requests may merge on green when the owner's Git
    grant permits and no failing-`main`, contended-Module serialization or
    overlapping high-consequence hold applies (with automated disarm on `main`
    failure where supported); independent review triggers mechanically under
    the five authoritative diff-router classes in
    [software activation](software-activation.md#the-pull-request-gate-and-diff-routing)
    (modifying, weakening or removing checks, fixtures, expected values or
    lint/CI/gate config, or adding skip/ignore/suppression markers;
    `PRODUCT_STRUCTURE.md`, Interface or external-pin changes; `ScopeOfWork.md`
    commitment, criterion or verification-entry changes; `HighConsequence`
    Modules; standing authority, workflows or governing prose) plus at
    deliverable activation and completion. Evidence by use still applies.
  After a merge, the pull-request check runs again on every push to `main`, and
  the full suite runs on `main` nightly (skipped only when the most recently
  finished full run passed at `main`'s current head) and on Agent 0's dispatch
  after a batch of merges; a non-passing run of either (failed, cancelled or
  timed out) opens or updates an issue labelled `nightly`. Heavy and
  live-external qualification runs once for the release candidate (or supplier
  pin update), not for each pull request; change-specific evidence a
  deliverable scope requires still applies to an affected pull request. Owner
  reservations
  (commitments, acceptance criteria, risk acceptance, holds, releases) apply
  subject to applicable, unrevoked owner delegations recorded in the project,
  within their scope and conditions. Present remaining reserved decisions and
  any change to repository settings, branch protections or required checks to
  the owner first. When an owner instruction overrides a standing rule, note
  the exception in the PR and ask once whether the standing rule should change.
- **What the repository keeps.** Produce the work and the minimum information
  needed to review, use or recover it. Describe the change at a high level in
  the PR; the session ends there and discovery starts anew next session. A
  record needs a concrete consumer,
  acceptance requirement or recovery need. Sort prose claims three ways: delete
  what merely repeats the code, move what can be enforced into types, linters or
  checks and delete the prose, and keep only real judgment or meaning (intent,
  scopes, product structure) short. Apply the same rule to source comments:
  enforce bans on workaround/deprecation markers, bare lint suppressions,
  commented-out code and workflow narration in linters and checks; default to
  no inline comments beyond compiler- or tool-required annotations (such as
  `// SAFETY:` or extracted public API docs) and brief one-line local *why*
  invariants where a non-obvious OS, concurrency or protocol constraint cannot
  be expressed in types or names and removing it would reintroduce a subtle
  defect (backed by a regression test where practical), recording durable
  meaning via `bounded-reconciliation` before closeout and leaving
  change-specific commentary in the pull request. Decisions edit
  the text they govern,
  not append registers. No receipts, notices, run records, accounts of the
  work, recovery notes or handoff chains; never hand-maintain derived progress
  or lifecycle state. Roles and methods
  come from repository files, never host-side agent definitions or harness
  configuration. Session routes are ephemeral: find current sessions by listing
  T3 threads. Agents save no memories; durable knowledge lives in Chirality.
  Scratch holds evidence, outputs and logs, never instructions. Once work is
  integrated, delete its scratch, worktrees, branches and build output unless an
  open review, named consumer or recovery need still uses them. The agent that
  delegated a child or reviewer is responsible for removing that agent's
  worktree and scratch under this rule, once it has confirmed they are no
  longer in use: a returned agent has no one else to do it.
- **Standing Git grant.** Record the owner's actual repository-scoped grant with
  their words; never write one by copying. Include the standing merge
  discipline under it: Agent 0 merges, arms auto-merge, decides landing order
  and assigns conflict repair (where a project operates under the gate-active
  regime and its owner Git grant permits, authors or Agent 0 may arm auto-merge
  on green for ordinary within-boundary pull requests while Agent 0 retains
  failing-`main` discipline, serialized treatment order and triggered review
  classes); **a failing `main` comes first** (binding both
  merging and arming auto-merge: before either, Agent 0 reads open `nightly`
  failure issues and the latest runs of `main`, because the absence of an issue
  does not show that `main` passed; if `main` is failing, Agent 0 disarms pull
  requests already armed — backed by automated disarm on `main` failure where
  supported — and has the failure repaired or the cause reverted
  before merging or arming anything else, while the repairing pull request may
  merge); and **conflicts and overlap** (a pull request that Git merges cleanly
  is not updated and re-run merely because another pull request touched the same
  file, except that where a merge to `main` since the pull request's base
  touched the same high-consequence area, the pull request takes `main` and its
  independent reviewer repeats the decisive comparison before Agent 0 merges it
  or arms auto-merge, and the later of two such pull requests stays unarmed
  until the earlier has landed and that update and repeated comparison are
  complete).

### Packaged product instructions

For an application that bundles agent instructions with its product, assign
those instructions to a named deliverable. Maintain canonical runtime assets in
the product's source locations. List the actual maintained and shipped paths in
`deliverable.yaml`. For generated copies, identify the maintained source and
generator.

For example, SWBPIPE DEL-16-06's canonical catalog is
`apps/desktop/src-tauri/resources/agent-capability-catalog.json`.
`tools/agent_catalog_resource.py` validates that resource against its witness
pin; the deliverable's scope governs its requirements.
Keep product build, test and CI independent of a sibling Library checkout.

The Library publishes the documents themselves for consumers to read and
identifies its edition; maintain its published documents in their Library source
homes.

### Local content

Each project fills these in for itself: the product identity; the two slots of
the common passages and, where it has no current decomposition, their opening
sentence; its required short check, full suite and heavy
qualification checks; its high-consequence list for verification and overlap
(judged by effect, not file location — for example numerical meaning, measure
definitions, persistence, permissions, destructive operations); and its local
boundaries. Owner delegations that extend authority (for example a standing
delegation to decide wording or scope within limits) are standing authority and
belong in `AGENTS.md`, stated as [Rules and grants](#rules-and-grants) says.
When relocating an existing delegation, preserve its scope, conditions and
reservations, and the owner's words where they are the grant itself. Keep local
sections to the decisions, boundaries and commands agents need; leave detailed
CI route and workflow mechanics in the workflow and script files that enforce
them rather than duplicating them in `AGENTS.md`.

## Checking a project

When reviewing a project that has selected this convention, examine the
following. A difference is an observation to assess against that project's
accepted basis. Preserve that basis until the project authorizes a change:

- a root `init-prompt.md` covers the bootstrap steps above; there is no `init/`
  folder or `loop/LOOP_INIT.md`;
- `CLAUDE.md` contains only `@AGENTS.md`;
- `AGENTS.md` carries the two common passages in the words given here, with
  only the named slots filled and the permitted opening sentence where it
  applies, and says nothing elsewhere that repeats or contradicts them;
- `AGENTS.md` covers the other standing subjects above under the project's
  authority, retaining the selected shared meaning and identifying local
  adaptations;
- standing authority, including any Git grant and owner delegations, is in
  `AGENTS.md`, each grant saying who may do what, where and under which
  conditions and reservations, with the owner's words only where they are the
  grant itself; relocated delegations retain their scope, conditions and
  reservations;
- `AGENTS.md` narrates no session or gate history and carries no status, and
  names no model;
- its commands work from the stated working directory with their stated
  prerequisites, and links resolve from the containing document. Distinguish
  inspection or a constructed walkthrough from an observed execution result.

Report differences to the project's Agent 0 as observations; the project
decides what to change.
