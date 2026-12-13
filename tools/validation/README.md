---
name: tools-validation-guide
description: Validation tools.
metadata:
  kind: instruction
  surface: tool
---
# Validation tools

## Path portability

`validate_path_anchors.py` checks executable repo-level instructions and
project live-entry surfaces for machine-local home paths. For a project that
declares `validation/portability_policy.json`, it also scans active AgentRuns
records and consumes the shared `tools/validation/surface_roles.py`
classification:

- active `CONTROL` records must use repo-relative paths or root tokens;
- active `EVIDENCE` records may preserve exact machine provenance;
- active `UNCLASSIFIED` records with machine paths fail closed;
- hash-bound historical exceptions are acknowledged only while every ledger
  field and the target file remain exact.

The validator reports semantic invariant counts rather than pinning aggregate
finding totals or a full-tree path list. Historical/non-active plans and
decisions are outside its execution-entry boundary.

Raw reproduction stdout/stderr storage is independent of path portability.
The piping `.gitattributes` rules apply `-diff -merge -text` only to those
checksum-governed `.txt` artifacts. Authored text remains under ordinary Git
diff inspection.

## Candidate whitespace

`validate_candidate_whitespace.py` preserves `git diff --check` for staged,
unstaged, and optional committed-range changes. It also closes Git's untracked
file seam by scanning non-ignored, non-binary untracked text candidates for
trailing spaces/tabs and surplus terminal blank lines. It reports exact paths
and lines and never rewrites files.

```bash
python3 tools/validation/validate_candidate_whitespace.py
python3 tools/validation/validate_candidate_whitespace.py --base-ref origin/main
```

This is an optional local diagnostic, not a commit or merge gate. Cosmetic
whitespace does not block CI. `validate_conflict_markers.py --base <ref>`
retains Git's unresolved-conflict-marker protection without gating whitespace. The former versioned pre-commit hook has been
removed; clones configured with `core.hooksPath=.githooks` no longer invoke it.
No Git configuration change is required.

The Library's `.editorconfig` settings may trim trailing whitespace in compatible
editors. Preserve intentional Markdown hard breaks and raw evidence bytes;
formatting alone does not warrant an evidence-repair or approval cycle.

## Decomposition structure checks (STR)

`validate_decomposition_registers.py` checks a decomposition before its
checkpoints. Its default family `XRG` cross-checks the companion registers;
this section is the usage contract of the optional family `STR`.

- **Invocation.** `python3 tools/validation/validate_decomposition_registers.py <EXECUTION_ROOT> --families XRG,STR [--main-document <path>] [--registers-dir <dir>] [--json <report>] [--strict] [--max-per-code <n>]`, run from the Library root as written. From another directory, give the script's own path (`python3 <library>/tools/validation/validate_decomposition_registers.py …`); it finds its imports from there, and path arguments are read relative to the current directory. `--list-checks --families XRG,STR` prints each check code with the rule it holds.
- **Inputs.** `Deliverables.csv` in `<EXECUTION_ROOT>/_Decomposition` or `--registers-dir`, and the main decomposition document. Without `--main-document`, it is the one Markdown file in the register folder that holds a Product Structure, Allocation or Examination and Integrated Path heading. A section is found by its heading text at any level, whatever number leads it, and runs to the next heading of the same or a higher level.
- **Dependencies.** Python 3 only.
- **Outputs.** A report on standard output: the findings, each with its code, severity, file, line where one applies and identifier, then a count by code. `STR-001` and `STR-002` (ERROR) report a Deliverable of `Deliverables.csv` with no entry of its own in the Allocation section or in the Examination and Integrated Path section. `STR-003` (ERROR) reports a Module whose Standing is `proposed` or `accepted` that no entry of the Allocation section marks `adds` or `changes`. `STR-004` (WARNING) names a check that was not made and why.
- **Write effects.** With `--json`, the report file and any missing parent directories of its path. Nothing else; no input is modified.
- **Failure behaviour.** Exit 0 with no ERROR finding, 1 with one (`--strict` counts warnings), and 2 with a one-line message on standard error when an input is unusable or the report cannot be written: the execution root or register folder is not a directory, a register cannot be read, `--main-document` is not a file, no single main document is found, or the `--json` path cannot be written (it is a directory, or lies under a file). The text report is printed before the report file is written. With `XRG` alone, an unwritable `--json` path is not handled: the tool ends in a Python traceback with exit 1, as it did before the STR family.
- **Limits.**
  - An entry is a table row whose first cell opens with one or more DeliverableIDs, or a list item that opens with them as its label (`- DEL-01-01: …`, `- DEL-01-01 — …`). A shared entry (`DEL-01-01, DEL-01-02`, `DEL-02-01 + DEL-04-03`) and a span within one Package (`DEL-01-01`–`DEL-01-03`) name each member. Headings, fenced code, blockquotes and running prose are not read, and `DEL-01-01-legacy` is not `DEL-01-01`. Fenced code is read as CommonMark reads it: a fence closes only on one of the same character and at least the same length.
  - A landing is read only inside an entry, in three forms: the Module then its mark (`MOD-02 changes`), the mark then its Module (`changes MOD-02`), and a grid whose header cells name Modules and whose body cells hold a list of marks and nothing else. Each landing is read on its own; landings are divided by semicolons, or by commas where each part holds a Module and a mark. A note in parentheses is never a source of marks. Where the Allocation section has entries and no landing can be read from any of them, `STR-003` is not made and `STR-004` says so.
  - `STR-003` reads Module rows from tables of the Product Structure section that have a `Standing` column. A Standing it cannot read is a `STR-004` for that Module.
  - STR shows that an entry exists, not that it is complete or right. It does not read the Interface Register, stewards, definers or treatments. A pass is a structural check; whether the decomposition is fit is the checkpoint's decision.

## Setup cross-checks (XSU)

`validate_setup_crosschecks.py` compares setup's files with the accepted
decomposition, once scopes and needs are authored.

- **Invocation.** `python3 tools/validation/validate_setup_crosschecks.py <EXECUTION_ROOT> [--main-document <path>] [--registers-dir <dir>] [--json <report>] [--strict] [--max-per-code <n>]`, run from the Library root as written. From another directory, give the script's own path (`python3 <library>/tools/validation/validate_setup_crosschecks.py …`); it finds its imports from there, and path arguments are read relative to the current directory. `--list-checks` prints each check code with the rule it holds.
- **Inputs.** `Deliverables.csv` in `<EXECUTION_ROOT>/_Decomposition` or `--registers-dir`; each `ScopeOfWork.md` frontmatter and each `deliverable.yaml` under `<EXECUTION_ROOT>/PKG-*/DEL-*`; and the Allocation section of the main decomposition document, found as STR finds it.
- **Dependencies.** Python 3 and PyYAML, since needs are parsed with the `tools.deliverables` reader. It needs no Git and no `HEAD`. Without PyYAML it exits 2 and compares nothing; the same files are then compared by reading, and that limit is stated.
- **Outputs.** A report on standard output: what was read and what was not compared, then the findings and a count by code.
  - `XSU-001` (ERROR): a scope's `deliverable_id` is absent from `Deliverables.csv`.
  - `XSU-002` (ERROR): its `package_id` differs from the register's `PackageID`.
  - `XSU-003`: `project_scope_refs` against `CoversScopeItems`, and `package_objective_refs` against `SupportsObjectives`. A reference the register row does not hold is an ERROR; one the frontmatter omits is a WARNING.
  - `XSU-004` (ERROR): a need whose source Deliverable is in a strictly later phase than its consumer.
  - `XSU-005` (ERROR): a declared order that no need carries. `XSU-006` (WARNING): the later Deliverable declares no need of the earlier and reaches it only through other needs.
  - `XSU-007` (WARNING): a declared order that could not be read, and so was not checked. Where `→` joins its elements, the finding names the arrow and asks for `>` or `->`.
- **Write effects.** With `--json`, the report file and any missing parent directories of its path. Nothing else; no input is modified.
- **Failure behaviour.** Exit 0 with no ERROR finding, 1 with one (`--strict` counts warnings), and 2 with a one-line message on standard error when an input is unusable or the report cannot be written: the execution root or register folder is not a directory, `--main-document` is not a file, the register cannot be read, a `deliverable.yaml` does not parse or disagrees with its folder's identity, with the register present a scope's frontmatter does not parse, or the `--json` path cannot be written (it is a directory, or lies under a file). The text report is printed before the report file is written. A check whose input is absent is printed as `SKIPPED` with its reason and does not change the exit code.
- **Limits.**
  - Only localities at `PKG-*/DEL-*` are read. Without `Deliverables.csv`, `XSU-001` to `XSU-004` are skipped and the scopes are reported as found and not read.
  - `XSU-004` compares the leading integer of each `PhaseHint`. A need whose consumer or source has a `PhaseHint` that opens with no number, or has no register row, is counted as not compared. Two Deliverables in one cycle of the needs graph are exempt; `python3 -m tools.deliverables --project <project> check` reports the cycle.
  - An order is read only where a list item or a table cell of the Allocation section declares it with the word `order` and a colon ahead of DeliverableIDs joined by `>` or `->`: `MOD-03 order: DEL-04-03 > DEL-02-04`. The chain may wrap within that item and ends at the end of its sentence; where another declaration follows in the same item or cell, it ends before that one, at the last semicolon between them or else where the next declaration begins. A finding gives the line on which the item or table row starts. Every element must be a whole DeliverableID; a declaration that uses a joiner and has any other element, or none that is one, is an `XSU-007` and no part of it is checked. The arrow `→` is not a joiner: a declaration that opens with two or more whole DeliverableIDs, any two of them joined by `→`, is also an `XSU-007` naming the arrow, and is not checked; an arrow in words after those IDs does not count. Other arrow characters are not recognised. A declared order with no joiner and no such arrow is an order stated in prose. An order stated any other way, and anything in a heading, fenced code, a blockquote or prose outside a list item or cell, is not read; the summary gives the number of chains read, so that zero is visible.
  - For each adjacent pair, a direct need is read from the later Deliverable's own `deliverable.yaml`, whether or not the earlier one has a file. Where the later Deliverable has no `deliverable.yaml`, the pair is counted and not reported.
  - A product of one Module has no Allocation section; orders it states in its Product Structure section are not read.
  - A pass is a structural check. It does not show that a need's condition is right, that an order is complete, or that a scope is suitable; those remain the reader's and the owner's.

## Role and workflow validation

Run `python3 tools/validation/validate_agent_instructions.py --json` and
`python3 tools/validation/validate_workflow_metadata.py --json` for the current
Library contract. Agent runtime configuration lives in `agents/registry.json`;
workflow resources are optional and restrictions live in `execution.json`.
`compatible_roles` may name any canonical role, including INTERLOCUTOR; a package
without a companion is indexed for the four core roles only.
The agent validator requires that registry; read historical instruction
snapshots at their recorded revision. Explicit historical skill directories
retain their old reader contract. Library G2/G3/G4 checks recognize `workflows/` as an
instruction surface alongside historical `skills/` inputs.


## Document metadata

Use [document metadata](../../docs/document-metadata.md) and its JSON Schema for
maintained Markdown headers. The role validator accepts the YAML header before
the four prose sections and checks the named instruction/role classification.
The document contract tests validate maintained entry, role, documentation,
tool-guide, workflow and skill headers, including rejection of status, date and
revision fields. Preserve `CLAUDE.md`, execution declarations and retained
historical editions in their established forms.

## CI step warrants

`validate_ci_warrants.py` checks that every `run:` step in the governed GitHub
Actions workflows names the rule or criterion it holds (`# Warrant: <reason>`)
or explicitly marks pure runner/dependency plumbing (`# Setup: <reason>`).

- **Invocation.** `python3 tools/validation/validate_ci_warrants.py [workflow ...] [--repo <dir>] [--json]`. With no positional arguments it checks `.github/workflows/governance-harness.yml`, `.github/workflows/nightly-full-suite.yml` and `.github/workflows/report-main-ci-failure.yml` under `--repo` (default: repository root).
- **Dependencies.** Python 3 and PyYAML. Needs no Git and no `HEAD`.
- **Outputs and write effects.** Prints a text summary (or JSON with `--json`) on standard output and writes nothing.
- **Failure behaviour.** Exit `0` on pass, `1` when any `run:` step lacks a contiguous preceding standalone YAML `# Warrant:` or `# Setup:` comment (evaluated at each step's own position, including YAML aliases, and never borrowing lines inside a preceding block scalar), has an empty or ambiguous annotation, has an empty `run:` body, or uses `# Setup:` on any command outside its explicit runner/dependency-installation allowlist (`pip` install/download/wheel/cache, `apt-get`/`dpkg`/`brew` install/update/download, basic shell plumbing, `/etc/os-release` sourcing, `command -v`/`-V`, and `--version`/`-V` probes, with optional `sudo`); exit `2` on missing, unreadable, malformed, duplicate-key (at any nesting depth), unresolved-alias, or zero-`run`-step workflow YAML.
- **Limits.** Verifies that a contiguous `# Warrant:` annotation exists and restricts `# Setup:` steps to its explicit shell allowlist (parsing `$(...)` and backtick substitutions, stripping shell comments and genuine heredoc bodies, and failing closed on unclosed heredocs or shell parse errors). It does not verify that a `# Warrant:` step's command adequately enforces the rule it cites.

## Python comment hygiene

`validate_python_comments.py` validates Python syntax via `ast.parse` and scans
Python `#` comments (`tokenize.COMMENT` tokens only) for bare
deferral/workaround markers (`TODO`, `FIXME`, `HACK`, `XXX`, `WORKAROUND`,
`DEPRECATED`, case-insensitive) and pull-request or review-round narration
(`PR #<n>`, `pull request #<n>`, `pull request <n>`, `review round`,
`round <n>`, case-insensitive).

- **Invocation.** `python3 tools/validation/validate_python_comments.py --base <ref> [--head <ref>] [--repo <dir>] [--json]` to scan regular `.py`/`.pyi` files added, modified or retyped between `<base>` and `<head>` from Git blobs (use empty tree `4b825dc642cb6eb9a060e54bf8d69288fbee4904` for a full-tree scan), or `python3 tools/validation/validate_python_comments.py --paths <file>... [--json]` to scan explicit files from disk.
- **Dependencies.** Python 3 only in `--paths` mode; Python 3 and Git in `--base` mode (disables Git replacement objects).
- **Outputs and write effects.** Prints per-finding lines and a summary (or JSON with `--json`) on standard output and writes nothing.
- **Failure behaviour.** Exit `0` on pass, `1` on hygiene findings or unparseable Python syntax/encoding (fails closed), and `2` on invalid arguments or unreadable repository directories, Git refs or files.
- **Limits.** Inspects `#` comments only; string literals, docstrings and Chirality domain identifiers (`DEL-xx-yy`, `SOW-nnn`) are intentionally excluded. Bare `# type: ignore` and `# noqa` suppressions are enforced separately by `ruff` (`PGH003`, `PGH004`) via `pyproject.toml`.
