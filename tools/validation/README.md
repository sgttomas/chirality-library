---
name: tools-validation-guide
description: Validation tools.
metadata:
  kind: instruction
  surface: tool
---
# Validation tools

## Verifying a Library change

Apply the [standing authority](../../AGENTS.md#verification-and-authority)
and the affected scopes. Review changes to the entry, roles, methods,
tools and instructions under the preceding rules. Keep that basis usable
and recoverable through verification and authorized adoption. Verify
both the result and the means used to change it. A proposed revision
cannot authorize itself or set its own review criteria.

Judge consequence by effect.

- Inspect or exercise a routine reversible change. For ordinary
  implementation run a focused check.
- For high consequence, run targeted regressions. The independent
  reviewer repeats the decisive comparison at the reviewed commit.
  This tier covers numerical meaning, persistence or destructive file
  operations (including scaffolding preservation and archive extraction),
  permissions, standing authority or shared role meaning, credential,
  boundary or leak scanners, consumer interfaces and schemas (including
  `deliverable.yaml`, query JSON, resolver output, `catalog.yaml` and
  `index.json`), and publication or release tooling.

### Testing policy

Apply the flipped testing pyramid to Library tests:

- Do not write traditional mocked unit tests for internal helpers or tests
  coupled to implementation details, and never add tests merely to raise line
  coverage. Apply this rule immediately to all new pull requests.
- Concentrate automated tests on two layers only: (1) **end-to-end (E2E)
  tests** along real CLI, Git, resolver, validation and archive paths, and
  (2) **integration tests for core domain contracts** (schema and interface
  `MustHold` invariants, known-answer checks, and irreversible safety or
  disclosure boundaries).
- Prune existing brittle or internal unit tests deliberately, not blindly —
  remove them only after verifying that every domain contract or safety
  boundary they covered is held by an E2E or contract integration test.

### Evidence by use

Exercise the affected work locally at the PR head. Record the revision,
commands, observations and limits in the PR in a form safe to publish.
Keep private evidence outside this public repository and PR, available
to the reviewer until merge. Separate content, executable behaviour and
consumer claims. [Exercise the system](../../skills/exercise-the-system/SKILL.md)
can help choose a case that would expose a plausible error.

Each required check names in one line the criterion, interface invariant,
boundary rule or fixed defect it protects. Remove unwarranted checks
under the applicable authority. Changes to required checks are reserved.
Never change an expectation merely to silence a failure. Reuse applicable
passes. Repeat checks when the change or an unresolved concern warrants it.
Report missing evidence as unverified. A test count or merge cannot
establish completion.

### Independent review

For every Library PR assign a fresh non-author under the owner's reviewer
count. Supply the exact revision, governing sources, authorized operations
and this rule, or a verified route to them. Use
[conduct-independent-review](../../skills/conduct-independent-review/SKILL.md).
Review the work directly, build and run where practical and state the
limits of examination. For interfaces check the
[register](../../execution/PRODUCT_STRUCTURE.md#interface-register)
and actual recipient.

A failed check, reproduced defect (including a trial-by-use miss) or
named unmet written criterion or contract requirement blocks. Other
findings are notes the integrator may drop. The result owner repairs
blockers and captures reproduced defects as checks. One round is normal.
For a blocking repair, give a fresh reviewer the findings and repair.
Recheck only the failures, including any landed defect check. Stop at
two rounds. The integrator resolves what remains within its authority.
No review waives a check, hold or reserved decision.

For an instruction or skill change claiming different agent behaviour,
the author or reviewer also commissions a blind trial. Give fresh agents
the same representative task under the earlier and proposed instructions,
without the author's conclusions. Include the difficulty and an earlier
success. Removing redundant text alone needs no trial.

### Change checks and release checks

The [hosted check](../../.github/workflows/governance-harness.yml)
runs on PRs and pushes to main. It uses [diff routing](../software_workflow/select_pr_route.py).
The PR records the change. No full suite is required at merge, and PRs merge on
a green short check plus review without merge-queue rebasing. Use the
[affected test runner](../run_affected_tests.py) for local focused
selection. Agent 0 dispatches the [full suite](../../.github/workflows/nightly-full-suite.yml)
after a batch of merges. For the nightly schedule and skip conditions use
that same definition. For failures, cancellations and timeouts on main see the
[reporter](../../.github/workflows/report-main-ci-failure.yml), real-time
`main`-CI failure alerts to Library Agent 0 and
the [Git grant](../../AGENTS.md#standing-git-grant); neither the absence of an
issue nor the absence of an alert proves `main` passed.

Evidence required by the affected scope is due on that change. When
material read by a named consumer changes, examine the exact candidate
with the maintained reader or fixtures under
[DEL-05-01](../../execution/PKG-05/DEL-05-01/ScopeOfWork.md) REQ-002.
Hold unresolved or incompatible changes until a supported path or
coordinated adapter exists. Heavy qualification runs once on the release
candidate and covers the [archive](../release/README.md), extraction and
tests, alignment manual HTML and named-consumer probes. It cannot replace
the earlier examination or authorize publication.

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
python3 -B tools/validation/validate_candidate_whitespace.py
python3 -B tools/validation/validate_candidate_whitespace.py --base-ref origin/main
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

- **Invocation.** `python3 -B tools/validation/validate_decomposition_registers.py <EXECUTION_ROOT> --families XRG,STR [--main-document <path>] [--registers-dir <dir>] [--json <report>] [--strict] [--max-per-code <n>]`, run from the Library root as written. From another directory, give the script's own path (`python3 -B <library>/tools/validation/validate_decomposition_registers.py …`); it finds its imports from there, and path arguments are read relative to the current directory. `--list-checks --families XRG,STR` prints each check code with the rule it holds.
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

- **Invocation.** `python3 -B tools/validation/validate_setup_crosschecks.py <EXECUTION_ROOT> [--main-document <path>] [--registers-dir <dir>] [--json <report>] [--strict] [--max-per-code <n>]`, run from the Library root as written. From another directory, give the script's own path (`python3 -B <library>/tools/validation/validate_setup_crosschecks.py …`); it finds its imports from there, and path arguments are read relative to the current directory. `--list-checks` prints each check code with the rule it holds.
- **Inputs.** `Deliverables.csv` in `<EXECUTION_ROOT>/_Decomposition` or `--registers-dir`; each `ScopeOfWork.md` frontmatter and each `deliverable.yaml` under `<EXECUTION_ROOT>/PKG-*/DEL-*`; and the Allocation section of the main decomposition document, found as STR finds it.
- **Dependencies.** Python 3 and PyYAML, since needs are parsed with the `tools.deliverables` reader. It needs no Git and no `HEAD`. Without PyYAML it exits 2 and compares nothing; the same files are then compared by reading, and that limit is stated.
- **Outputs.** Standard output identifies the comparisons and skips, then lists findings and counts by code. `--max-per-code` limits the displayed findings only. The JSON report retains the summary and findings and adds `coverage`.
  - `XSU-001` (ERROR): a scope's `deliverable_id` is absent from `Deliverables.csv`.
  - `XSU-002` (ERROR): its `package_id` differs from the register's `PackageID`.
  - `XSU-003`: `project_scope_refs` against `CoversScopeItems`, and `package_objective_refs` against `SupportsObjectives`. A reference the register row does not hold is an ERROR; one the frontmatter omits is a WARNING.
  - `XSU-004` (ERROR): a need whose source Deliverable is in a strictly later phase than its consumer.
  - `XSU-005` (ERROR): a declared order that no need carries. `XSU-006` (WARNING): the later Deliverable declares no need of the earlier and reaches it only through other needs.
  - `XSU-007` (WARNING): a declared order that could not be read, and so was not checked. An unsupported separator such as `→` or `⇒` leaves the entire declaration unchecked. Check the intended direction, use `>` or `->` and rerun.
- **Write effects.** With `--json`, the report file and any missing parent directories of its path. Nothing else; no input is modified.
- **Failure behaviour.** Exit 0 with no ERROR finding, 1 with one (`--strict` counts warnings), and 2 with a one-line message on standard error when an input is unusable or the report cannot be written: the execution root or register folder is not a directory, `--main-document` is not a file, the register cannot be read, a `deliverable.yaml` does not parse or disagrees with its folder's identity, with the register present a scope's frontmatter does not parse, or the `--json` path cannot be written (it is a directory, or lies under a file). The text report is printed before the report file is written. A check whose input is absent is printed as `SKIPPED` with its reason and does not change the exit code.
- **Reading coverage.** Start with the pairs you expected. With both receiving declarations present, `order: DEL-01-01 > DEL-01-02` and `order: DEL-01-02 ⇒ DEL-02-01` give one comparison. Only the first pair ran. Swapping the separators keeps that count and changes which need was checked.
  - `coverage.orders` is `null` if the document or Allocation section was unavailable and `[]` if the section contained no declaration in a list item or table cell. Each declaration carries its text, file, starting line of the item or row, and status (`read`, `unread` or `prose`). Only a read order has entries in `pairs`. For other declarations, `ids` shows any opening IDs the reader could identify. Inspect the text for the rest.
  - Each pair names the earlier and later IDs. `compared` records whether the check ran. Its `result` distinguishes a direct need, indirect reach and a missing need from skips for a missing receiving declaration, repeated pair or self-pair. Direct matches cite every matching need index in the receiving file. A receiver can name an earlier Deliverable that has no file.
  - `coverage.register_ids`, `scopes` and `declarations` identify register rows, scope files and consumer files. Need indices start at zero. Each need gives its source and the phases compared or the reason for skipping it. For the ledger and the lines matching each registered ID in Allocation and Examination, use the [combined XRG and STR check](#decomposition-structure-checks-str). Its `coverage` distinguishes an unavailable comparison (`null`) from a missing entry (an empty line list).
- **Limits.**
  - Only localities at `PKG-*/DEL-*` are read. Without `Deliverables.csv`, `XSU-001` to `XSU-004` are skipped. Scopes are listed without reading their contents. Order checks can still run.
  - `XSU-004` compares the leading integers of the consumer and source `PhaseHint` fields. A missing register row or a hint without a leading number counts as an uncompared Deliverable need. Unknown and other non-Deliverable sources and downstream obligations fall outside these totals. Deliverables in one cycle are exempt from a later-phase finding. The [deliverable queries](../deliverables/README.md) report cycles.
  - Declare an order in an Allocation list item or table cell with `order:` followed by whole DeliverableIDs joined by `>` or `->`. A chain can wrap within an item and ends at the sentence boundary. A second declaration in the same item or cell ends the first at the last intervening semicolon or, without one, at the next declaration.
  - A malformed element in a joined chain yields `XSU-007`. So does an opening sequence of whole IDs separated by other symbols or whitespace alone, including a mixture with supported joiners. Words between IDs such as “before” remain prose. An arrow such as `⇒` in words after the chain does not count as a separator. Inspect prose, headings, fenced code, blockquotes and orders outside these forms by reading. A single-Module product may state its order in Product Structure and have no Allocation section.
  - Zero findings can accompany zero comparisons. These checks establish neither completeness nor whether a need, order or scope is suitable for a particular use.

## Role and skill validation

From the Library root with Python 3.12+ and PyYAML, run

```sh
python3 -B tools/validation/validate_agent_instructions.py --json
python3 -B tools/validation/validate_skill_metadata.py --json
python3 -B tools/validation/build_skill_index.py --check
```

The role check reads `agents/registry.json` and the five role texts.
The skill check reads the catalog, package entries, resources, execution
conditions and generated index. Use `--root` for another skill root.
Missing, unreadable or invalid inputs fail validation. The JSON report
separates catalog and index issues from per-package findings. A valid
package can still be ineligible for a role or lack a required binding
for a particular use. Check the [resolver](../skill_runtime/README.md)
for that use.

The index check compares exact bytes without writing. To rebuild it omit
`--check`. Bundled inspection checks each package against the selected
Library's integrity file. An intentional source change follows the
[authoring procedure](../../skills/README.md#change-a-bundled-skill).
No validation command registers skills or evaluates workflows.

## Document metadata

Use [document metadata](../../docs/document-metadata.md) and its JSON Schema for
maintained Markdown headers. The role validator accepts the YAML header before
the four prose sections and checks the named instruction/role classification.
The document contract tests validate maintained entry, role, documentation,
tool-guide and skill headers, including rejection of status, date and
revision fields. Preserve `CLAUDE.md`, execution declarations and retained
historical editions in their established forms.

## CI step warrants

`validate_ci_warrants.py` checks that every `run:` step in the governed GitHub
Actions workflows names the rule or criterion it holds (`# Warrant: <reason>`)
or explicitly marks pure runner/dependency plumbing (`# Setup: <reason>`).

- **Invocation.** `python3 -B tools/validation/validate_ci_warrants.py [workflow ...] [--repo <dir>] [--json]`. With no positional arguments it checks `.github/workflows/governance-harness.yml`, `.github/workflows/nightly-full-suite.yml` and `.github/workflows/report-main-ci-failure.yml` under `--repo` (default: repository root).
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

- **Invocation.** `python3 -B tools/validation/validate_python_comments.py --base <ref> [--head <ref>] [--repo <dir>] [--json]` to scan regular `.py`/`.pyi` files added, modified or retyped between `<base>` and `<head>` from Git blobs (use empty tree `4b825dc642cb6eb9a060e54bf8d69288fbee4904` for a full-tree scan), or `python3 -B tools/validation/validate_python_comments.py --paths <file>... [--json]` to scan explicit files from disk.
- **Dependencies.** Python 3 only in `--paths` mode; Python 3 and Git in `--base` mode (disables Git replacement objects).
- **Outputs and write effects.** Prints per-finding lines and a summary (or JSON with `--json`) on standard output and writes nothing.
- **Failure behaviour.** Exit `0` on pass, `1` on hygiene findings or unparseable Python syntax/encoding (fails closed), and `2` on invalid arguments or unreadable repository directories, Git refs or files.
- **Limits.** Inspects `#` comments only; string literals, docstrings and Chirality domain identifiers (`DEL-xx-yy`, `SOW-nnn`) are intentionally excluded. Bare `# type: ignore` and `# noqa` suppressions are enforced separately by `ruff` (`PGH003`, `PGH004`) via `pyproject.toml`.
