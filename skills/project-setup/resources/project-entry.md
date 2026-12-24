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
| `tools/`, `skills/` | What mechanical checks and local methods exist? | With the tool or method |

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
   not. Include the controlling sources reached from the entry, such as
   verification and contribution rules, in the comparison. Inspect changed
   material before its first use.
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
   loading other role and skill instructions from that same Library source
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

Give a new agent what it needs **before choosing a method or acting**.
Keep identity, relationships, authority, boundaries and the occasions
that require particular instructions visible in the entry. Put the
detailed directions where the participant needs them. A required step
must be reachable from the entry even if the host suggests no skills.

1. Identify the project, its current course, local boundaries and frozen
   work. Link to the [selected posture](#posture-for-the-phase) if applicable.
2. Give the [agent relationships](#the-common-passages), selected Library
   and limits of cross-project authority. Identify the roles the agent
   should read before delegation or representation.
3. Link the development entry to the accepted basis, work register and
   any product structure. Distinguish proposals from adopted work.
   Include the [work passage](#the-common-passages) below.
4. State who can change a commitment, grant or hold. Keep the local
   duties for contributions, custody, records, verification, review and
   integration alongside the links to their [procedures](#shared-text).
5. Preserve the project's own [grants and their conditions](#rules-and-grants).

### The common passages

Use this edition's wording for the three sections below when adopting the
convention. They can be separated by the local entry and selection rules.
Replace the query slot with a link to the applicable guide. It must give
the exact project invocation, working directory, dependencies, failure
route and limits. A project with no current accepted decomposition says
when the work passage will apply. Where a local rule or unavailable
capability prevents adoption, identify the difference and preserve the
existing basis pending a decision.

```markdown
## How agents are organised

You work within the Chirality Framework, described in
`docs/thesis/CHIRALITY_FRAMEWORK.md` in the selected Library.

**Whose capability is extended?** Let what people are trying to understand,
accomplish and change, and what they must stand behind, guide your
contribution. Bring discoveries that call the undertaking into question
back to those who can change it.

The user selects models and reasoning effort for this session and its
delegates. If a selection is unavailable, report it and leave the choice
with the user. Files, skills and workflows cannot choose substitutes.

- Agent 0 (`HELP_HUMAN`) holds the whole project with the owner. If no other agent
  holds that responsibility, a sole agent working with the owner takes it and reads that role.
- A Type 1 (`HELPS_HUMANS` for design or `WORKING_ITEMS` for implementation)
  owns an undertaking in its own top-level thread. Agent 0 or a Type 1 can
  start one. If the host cannot, Agent 0 tells the owner. Never substitute a child.
- A Type 2 is a child with one bounded assignment. It returns to the caller
  and starts no agents. Agent 0 and Type 1 may delegate to `TASK`.
- When the owner opts in, Agent 0 keeps one continuing child, the `INTERLOCUTOR`,
  for consequential advice outside PRs and review. Agent 0 decides.

Use one coordinator per result and disjoint concurrent writes. Give the role,
purpose, what remains open for this contribution, basis, read and write limits,
reserved choices, review, integrator and return route. The result owner
repairs it. The caller checks the return against the work and owns cleanup
for its delegates. Type 1 alerts Agent 0 and the integrator when steering
changes scope or fit.

## How the work is organised

The scope governs. Read it and the declared needs before the code. See the
[LOCAL: link to the project query guide] for `neighborhood` by purpose or
`touches main...HEAD` by change. If a query fails, report it and read the sources.
Before merge the author applies `bounded-reconciliation` in the same PR
and the integrator checks agreement. Use `create-skill` before writing
or revising skills. Regenerate affected indexes from source. Refer questions of
purpose or practice to Agent 0 and the human for `reflect-on-work`.

## Before you finish

Whoever does the work closes it, before reporting it done and before its
thread is settled.

1. **Reconcile.** Apply `bounded-reconciliation` before merge, and again if the
   work has changed since. State in the PR what you compared and corrected, or
   that nothing needed correcting. The integrator does not merge without this.
2. **Clean up.** Remove what you created or downloaded: scratch, clones,
   downloads, build output, worktrees and branches. This includes reviews
   and abandoned work. First check for uncommitted or unpushed work and
   anything still in use, and keep what you find. Delete by full path, in
   a command of its own. Remove worktrees and branches with Git, without
   forcing. Git does not warn about ignored files or commits on no branch,
   so look for those first. If a deletion is refused, do not work around
   it. Report what is left, its size and who will remove it.

Before downloading, look for an existing copy.
```

A Type 1 starts in a separate top-level thread. The role registry
describes child eligibility. Only an agent holding Agent 0's
responsibility uses the Interlocutor, after the owner opts in. Check
the actual host operations before relying on either route.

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

#### Which material belongs where?

- **Selection.** Name the project’s Library location and agreed edition,
  revision or tracked line, and how to verify it. A path alone is insufficient.
  Load the role from `agents/AGENT_<ROLE>.md` and consult `skills/index.json`
  at that source. Select by `Skill: <name>` or qualified identity. Check
  the origin, role and `execution.json` restrictions. Expose conflicts
  with installed copies and missing prerequisites. Pause only dependent
  work. A listing or a role grants no host permissions. Supply the source
  and revision with dependent results. Keep private drafts outside
  discovery and loaders. Use repository sources and host facts in briefs.
  Keep instructions out of scratch. Agents save no memories.
- **Agent 0.** Give each project one top-level Agent 0. When work needs
  another project, verify the current recipient in T3 Code and communicate
  only with affected projects. A message carries no authority. Keep the
  session IDs out of the instructions. The caller's role covers
  assignments, evidence, returns and cleanup.
- **Local procedures.** Give each rule one home. Link from the occasion
  that needs it. Put the contribution and recovery route with contributor
  guidance, the search example with the query instructions and verification
  details with local checks. Keep repository grants and decision boundaries
  in `AGENTS.md`. Use the selected Library’s skills for reusable methods.
  A host may deliver only the chosen entry. Give the recipient the applicable
  local rules or a verified way to read them. Leave missing evidence open.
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

#### Local verification and review

Keep the obligations and authority in the entry. Give the following
details in the project's verification guidance. Apply the [adoption
rules](#adopting-revised-verification-rules) before changing local controls.

- **Review.** No agent approves its own work. The owner determines reviewer
  count. Every PR receives independent review except where local verification
  rules expressly allow ordinary within-boundary code changes under an
  owner-accepted gate. Assign a fresh non-author to use
  [conduct-independent-review](../../conduct-independent-review/SKILL.md)
  at the reviewed revision. The reviewer examines primary sources and
  exercises the work where practical. Require a failed check, reproduced
  failure (including a trial miss) or named unmet written obligation to
  block. Treat other suggestions as notes. Capture reproduced defects as
  checks. After repairs allow one fresh recheck of the failures and their
  checks. The integrator then resolves what remains within its authority.
  No round waives a check or a reserved decision.
- **Changed agent conduct.** For a claim that instructions change behaviour,
  the author or reviewer also arranges a blind trial. A fresh agent tries
  representative work without the author’s conclusions. Removing redundant
  text alone requires no trial.
- **Testing policy (flipped pyramid).** Do not write traditional mocked unit
  tests for internal helpers or tests coupled to implementation details, and
  never add tests merely to raise line coverage. Concentrate automated tests on
  two layers only: (1) **end-to-end (E2E) tests** along real user, caller or
  system paths (real binaries, real Git/DB/UI flows), and (2) **integration
  tests for core domain contracts** (Interface `MustHold` invariants,
  known-answer engineering or numerical checks where a wrong answer would not
  crash, and irreversible safety or segregation boundaries). Apply this rule
  immediately to all new pull requests. Prune existing brittle or internal unit
  tests deliberately, not blindly — remove them only after checking that any
  domain contract or safety boundary they covered is held by an E2E or contract
  test. For shipped UI or application features where incremental exposure
  reduces risk, pair fast merges with feature flags or staged rollout.
- **Verification and authority.** Inspect or exercise routine reversible
  changes. Give ordinary implementation a focused check. Judge consequence
  by effect. For high-consequence changes run targeted regressions and have
  an independent reviewer run the decisive comparison at the reviewed commit.
  Never change an expected result merely to silence a failure. Every required
  check names in one line what it holds (a criterion, an Interface invariant, a
  boundary rule, or a fixed defect), so a failure identifies the broken rule; a
  check that can name none is removed (under the owner's authority where it
  changes required checks).
  Before merge require the applicable review above and both of the following.

  - One short hosted check on the exact head. Scan every change for credentials,
    escaping links, conflict markers and execution boundary violations and run
    structural, metadata and instruction validators. Add lint and syntax or
    compile checks for code or CI workflow changes. For software, apply the
    [selected checks and time budget](software-activation.md#the-pull-request-gate-and-diff-routing).
    Keep the full suite off the pull request, and merge on a green short check
    plus review without merge-queue rebasing.
  - Evidence by use. The author exercises the affected behaviour at the head
    commit and records that revision, commands, results and limits in the pull
    request. Reuse applicable runner evidence. Keep private evidence out of
    public material and available to the reviewer until merge.

  Repeat the required check on every push to `main`. Run the full E2E and
  contract suite nightly and on Agent 0's dispatch after a batch of merges,
  backed by real-time `main`-CI failure alerts (such as webhook-triggered
  alerts to Agent 0) so regressions surface immediately without holding up
  pull-request merges. Skip a scheduled run only if the last completed full run
  passed on the current head.
  Apply the main protection below to both. Run heavy and live-external
  qualification once for the release candidate or supplier pin update.
  Evidence a deliverable scope requires for a change remains due on the
  affected pull request. Owner reservations (commitments, acceptance criteria,
  risk acceptance, holds, releases) apply
  subject to applicable, unrevoked owner delegations recorded in the project,
  within their scope and conditions. Present remaining reserved decisions and
  any change to repository settings, branch protections or required checks to
  the owner first. When an owner instruction overrides a standing rule, note
  the exception in the PR and ask once whether the standing rule should change.

#### Contribution and custody

Keep the prohibition on disclosing private material and on changing
accepted evidence visible at entry. Link intake to the project’s own
content decision. Before moving or retiring a holding, inspect affected
uses and establish the replacement or historical standing, recovery
and authority to remove it. After interruption establish actual effects,
the usable result, open conditions, holder and authority to resume or
release. Distinguish coordination from enforced exclusion. Silence
and elapsed time grant no right to discard work.

- **Records.** Keep what a consumer, acceptance or recovery requires.
  Describe the change briefly in the PR. A new session establishes the
  situation afresh. Edit decisions at their source. No parallel registers,
  receipts, notices, run accounts, recovery notes, handoff chains or
  hand-maintained progress or lifecycle state.
- **Prose and comments.** Remove duplication of code. Use types and checks
  for enforceable constraints. Keep a brief explanation of consequential
  intent. Enforce bans on workaround and deprecation markers, bare lint
  suppressions, commented-out code and workflow narration in linters and
  checks. Reserve inline comments for required annotations (such as
  `// SAFETY:` or extracted public API docs) and a one-line explanation of
  a subtle OS, concurrency or protocol invariant that types and names cannot
  express. Back it with a regression check where practical. Use
  `bounded-reconciliation` for durable meaning and the PR for change-specific
  discussion.
- **Cleanup.** Whoever did the work cleans up [before finishing](#the-common-passages),
  whether it was integrated, reviewed or abandoned. Remove only what was
  created or downloaded for that work, with the temporary folders its tools
  made. Keep uncommitted and unpushed work and what a review that is open or
  due, a named consumer or recovery needs, and report it. The delegating
  agent checks this for children and reviewers and removes what they could not.

#### Integration

Keep the actual repository-scoped Git grant in the entry in the owner's
words. Never copy one from another project. Preserve the local terms of
merge authority and the [main protection](#protecting-main) that applies.
Agent 0 merges, arms auto-merge, decides order and assigns conflict repair.

A clean merge touching the same file alone needs no update. When changes
on main since the PR base reached the same high-consequence area, keep
the later PR unarmed until the earlier one lands, take main into the
later PR and have its independent reviewer repeat the decisive comparison
before merge or arming.

### Protecting main

At setup identify which decisions require each check and which checks are
optional, and wire real-time `main`-CI failure alerts (such as a repository
webhook alerting Agent 0 on non-passing `main` runs) alongside issue reporting
so regressions on `main` surface immediately. Before merging or arming
auto-merge, Agent 0 checks open `nightly` issues and the latest runs on `main`;
neither the absence of an issue nor the absence of an alert proves `main`
passed. Open or update a `nightly` issue for any failed, cancelled or timed-out
run there. Preserve the original outcome. Disarm pull requests covered by a
hold, automatically where supported.

- A confirmed regression from any source stops all merges and arming except
  to repair or revert it. Apply the same hold while investigating a reported
  violation, failed test or unexplained crash. If investigation establishes
  only an interruption, apply the evidence rule below.
- If required evidence is missing, immediately hold affected changes and
  arming, including dependent work. Hold all if the exposure is uncertain.
  Allow one retry on the same revision. A timeout never passes. If the retry
  fails, diagnose the cause. After restoring a runner or missing input,
  recover the evidence on the original revision where possible. If recovery
  requires a repository change, the hold permits a reviewed repair or revert
  under the project's merge requirements. Exercise the repair on its new
  revision. Keep the hold on other exposed work until every missed obligation
  is met. A later run suffices only if its tree includes the change and its
  checks and inputs cover the missed work, including any required diff ranges
  and exact artifacts. An unrelated green run cannot clear the hold.
- An incomplete optional run alone creates no hold. Classify the result by
  what was required and what failed, regardless of schedule. Release checks
  remain due at release.

### Adopting revised verification rules

Compare standing instructions, jobs, protections and actual merge practice
with this guidance. Give the owner separate choices to retain, replace or
retire any review exception, coverage veto and required mutation testing.
Reconcile main protection and real-time `main`-CI alerting too. When adopting
the two-layer testing policy in an existing repository, apply the ban on
mocked or internal unit tests immediately to new pull requests and prune
legacy unit tests deliberately — verifying before each removal that any domain
contract or safety boundary it covered is held by an E2E or contract
integration test. Show what each control protects, measured
costs, alternatives and gaps in evidence. A proposed review exception needs
its own owner-approved case for how missed routing and inadequate tests
would be detected. Keep existing rules and grants until changed under project
authority. Apply decisions already made. Resolve differences before copying
the common passages or claiming adoption. No standing file or edition
changes by updating this template. If the owner retains a conflicting
rule, identify that passage as unadopted. Retain the basis needed to apply
it, such as the [4.0.2 review conditions](https://github.com/sgttomas/chirality-library/blob/library-v4.0.2/workflows/project-setup/resources/software-activation.md#the-pull-request-gate-and-diff-routing)
for a project that selected them.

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

Each project supplies its identity, local authority, query guide and
applicability of the work passage. Name its required short check, full
suite and heavy qualification checks. Identify high-consequence effects for
verification and overlap (numerical meaning, measure definitions,
persistence, permissions or destructive operations, for example).
State local boundaries. Owner delegations that extend authority (for example a standing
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
- `AGENTS.md` carries the three common passages in the words given here, with
  the local guide linked and any condition on when they apply. Check that
  the user retains model and effort choices and that the host can supply
  each required role, method, local instruction and resource. Test an
  unavailable selection and a same-name personal copy before relying on
  discovery. No authority comes from either copy alone.
- `AGENTS.md` covers the other standing subjects above under the project's
  authority, retaining the selected shared meaning and identifying local
  adaptations;
- standing authority, including any Git grant and owner delegations, is in
  `AGENTS.md`, each grant saying who may do what, where and under which
  conditions and reservations, with the owner's words only where they are the
  grant itself; relocated delegations retain their scope, conditions and
  reservations;
- `AGENTS.md` carries no session history or status and selects no model.
  Exercise the route as an assignee and as an independent reviewer. Check
  what happens if the requested model is unavailable or an action would
  exceed the assignment. Leave the choice with the user.
- When adopting revised passages, examine the project's references and any
  readers that rely on the previous headings or wording. Preserve existing
  grants and required checks until their owner changes them.
- its commands work from the stated working directory with their stated
  prerequisites, and links resolve from the containing document. Distinguish
  inspection or a constructed walkthrough from an observed execution result.

Report differences to the project's Agent 0 as observations; the project
decides what to change.
