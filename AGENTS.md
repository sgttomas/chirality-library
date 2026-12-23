---
name: chirality-library-standing
description: Carry Library work under its standing authority and boundaries.
metadata:
  kind: instruction
  surface: standing
---
# Chirality Library repository instructions

<a id="library-and-root"></a>
This is `sgttomas/chirality-library`. Records before 2026-11-05 call this Library “Root”.
Root now means the separate private project `sgttomas/chirality`. App v3 and Runtime
are frozen. Development or verification of either requires explicit reactivation.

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

## Roles and skills

Use this checkout’s revision. Read `agents/AGENT_<ROLE>.md` once before work.
Select from [the index](skills/index.json) by `Skill: <name>` or
qualified identity. Check the source and `execution.json` limits. Expose collisions.
Load only what a step needs. No installed copy overrides this checkout.
Roles grant no host permissions. Report missing sources and pause only dependent work.
Use only repository sources and host facts in briefs. Keep instructions out
of scratch. Save no memories.

## Coordination between projects

Each project has one top-level Agent 0 in T3 Code. For cross-project work,
Library Agent 0 reads the other project’s session to verify its current Agent 0
and contacts it directly with the need, revision, files and blocking effect.
Contact only affected projects. Messages confer no authority across projects.
Root’s Agent 0 and its assignees may contribute here through our PR process
within owner-authorized work. Root may open owner-approved issues here.

## Chirality Library development entry

Work from current steering, repository and PR state. Start with the [PRD](docs/PRD.md),
[accepted decomposition](execution/_Decomposition/_LATEST_ACCEPTED.md) and
[register](execution/_Decomposition/Deliverables.csv). Before choosing software
work, check [structure and interfaces](execution/PRODUCT_STRUCTURE.md).
Keep the structure current. Changing a module’s steward package requires a scope amendment.

## How the work is organised

The scope governs. Read it and the declared needs before the code. See the
[query guide](tools/deliverables/README.md) for `neighborhood` by purpose or
`touches main...HEAD` by change. If a query fails, report it and read the sources.
Before merge the author applies `bounded-reconciliation` in the same PR
and the integrator checks agreement. Use `create-skill` before writing
or revising skills. Regenerate affected indexes from source. Refer questions of
purpose or practice to Agent 0 and the human for `reflect-on-work`.

## Holding changes and recovery

Before editing, check affected uses and resources. Before a move or retirement
establish replacement or historical standing, recoverability and removal rights.
Resume from actual state and current authority. Check uncertain effects before retrying.
Respect unresolved custody. Silence and elapsed time confer no disposal rights.
Route contributions through Library Agent 0 for required content approval before integration.

## Working cycle

Follow [the work entry](#how-the-work-is-organised) from scope through reconciliation
and [close it](#before-you-finish).
Protect frozen snapshots and accepted evidence. Keep credentials and private data out of public work.
Edit decisions where they govern. Keep only what a consumer, acceptance or recovery needs.
No parallel records, handoff logs or manual progress state. Follow [Develop and contribute](README.md#develop-and-contribute)
for local rules on records, contributions, exceptional custody and cleanup when they apply.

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

## Verification and authority

The owner decides acceptance, release, risk acceptance and holds, and reserves
changes to commitments, acceptance criteria, repository settings, protections and required
checks. Only unrevoked delegations recorded here apply, within their stated terms.
None is recorded. Present unresolved choices with their consequences.
Apply decisions already given. Continue unaffected work. Quote the owner’s words
for reserved decisions in the PR. Record an override there and ask once whether
the standing rule should change. Each consumer decides adoption.

When changing the Library, use the [verification guide](tools/validation/README.md)
to match checks to consequence. Never evade a criterion, weaken its check or
claim an unverified pass. Require evidence by use from the author and `harness` on the
exact PR head, plus fresh independent review before merge. No self-approval.
The owner sets reviewer count. Reviewers use `conduct-independent-review`.
Allow one fresh recheck of failures only. No review waives a check or decision.
For claims of changed agent behaviour, arrange a blind trial alongside review.

High-consequence changes require focused regression and the reviewer’s own
decisive comparison at the reviewed revision. Check interface obligations.
Use affected consumers’ maintained readers or fixtures at the change. Hold incompatible
changes until a supported path or coordinated adapter exists. For qualification
apply [DEL-05-01](execution/PKG-05/DEL-05-01/ScopeOfWork.md). No merge publishes an edition.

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
