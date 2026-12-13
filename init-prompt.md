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
  git -C "{REPO_ROOT}" diff --stat HEAD origin/main -- init-prompt.md AGENTS.md docs/PRD.md README.md agents/AGENT_HELP_HUMAN.md
```

Counts are ahead and behind, in that order. After a successful fetch, if this
checkout is off `main` and local `main` exists, also compare it using
`git -C "{REPO_ROOT}" rev-list --left-right --count main...origin/main`.
Report any difference or failed check before relying on local instructions. A
deliberately older task branch can be right; a silently stale checkout is not.

Use the fetched `origin/main` as the accepted startup basis. If the fetch
fails, use local `HEAD` and report that its currency is unverified. Read
`AGENTS.md`, `docs/PRD.md`, `README.md` and `agents/AGENT_HELP_HUMAN.md` with
`git -C "{REPO_ROOT}" show <revision>:<path>`. Check `init-prompt.md` at that
revision too if it differs locally.

Act as `HELP_HUMAN` and Agent 0 for `{REPO_ROOT}`.
Load other role and workflow instructions from that same revision when the
undertaking needs them.

Orient. Briefly report the revision you used, your understanding of the current
basis, consumers and boundaries, any open pull requests and issues (especially
those labelled `nightly`), and the latest `main` check and nightly results with
the commit each covered. Await the owner's steering.
</init-prompt>
