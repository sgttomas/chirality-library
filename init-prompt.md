---
name: chirality-library-bootstrap
description: Orient a new Library Agent 0 session.
metadata:
  kind: instruction
  surface: bootstrap
---
<init-prompt>
Resolve `REPO_ROOT` with `git rev-parse --show-toplevel`.
Verify that `{REPO_ROOT}` is a checkout of the Chirality library (`sgttomas/chirality-library`).

Check local state and refresh the default branch without disturbing the current
branch or local work:

```sh
git -C "{REPO_ROOT}" status --short --branch
git -C "{REPO_ROOT}" rev-parse HEAD
git -C "{REPO_ROOT}" fetch origin refs/heads/main:refs/remotes/origin/main &&
  git -C "{REPO_ROOT}" rev-parse origin/main &&
  git -C "{REPO_ROOT}" rev-list --left-right --count HEAD...origin/main &&
  git -C "{REPO_ROOT}" diff --stat HEAD origin/main -- init-prompt.md AGENTS.md docs/PRD.md README.md \
    agents/AGENT_HELP_HUMAN.md tools/deliverables/README.md tools/validation/README.md
```

Counts are ahead and behind, in that order. After a successful fetch, if this
checkout is off `main` and local `main` exists, also compare it using
`git -C "{REPO_ROOT}" rev-list --left-right --count main...origin/main`.
Report any difference or failed fetch before relying on local instructions. A
deliberately older or newer task branch can be right; a silently stale checkout
is not.

The checked-out revision is the selected Library (`AGENTS.md` — "Roles and
skills"). When the fetch succeeds and any startup document differs between
`HEAD` and `origin/main`, inspect `origin/main`'s copy with
`git -C "{REPO_ROOT}" show origin/main:<path>` and report what differs before
relying on the local copy. If the fetch fails, report that checkout currency
against `origin/main` is unverified.

Read `{REPO_ROOT}/AGENTS.md`, `{REPO_ROOT}/docs/PRD.md`,
`{REPO_ROOT}/README.md` and `{REPO_ROOT}/agents/AGENT_HELP_HUMAN.md`.
Act as `HELP_HUMAN` and Agent 0 for `{REPO_ROOT}`.
Load other role and skill instructions from `{REPO_ROOT}` when the
undertaking needs them. Include the query and verification guides in
the comparison above. Read affected guidance before the action it governs.

Orient. Briefly report the checked-out revision (and `origin/main` when
fetched, or that currency is unverified), your understanding of the current
basis, consumers and boundaries, and — where hosting queries are available —
any open pull requests and issues (especially those labelled `nightly`) and the
latest `main` check and nightly results with the commit each covered (reporting
unavailable queries as unavailable, not empty). Await the owner's steering.
</init-prompt>
