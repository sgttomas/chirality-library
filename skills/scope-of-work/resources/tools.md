---
name: scope-of-work-tools
description: Inspect scope formats, validate contracts and derive exact checklists.
metadata:
  kind: instruction
  surface: reference
---
# TOOL POLICY — scope-of-work

## Inspect the format

Use `python3 -B` for every tool here, from the selected Library root,
substituting actual paths.
Inspect the deliverable directory before editing or deriving anything.
Bind `ScopePath` to that directory. The [command limits](../execution.json)
cover targets under it, so pass the full scope file path. The validator
inspects the containing directory even when the file is absent.

```sh
python3 -B tools/scope_of_work/validate_scope_of_work.py <DEL-path>/ScopeOfWork.md --json
```

Read `format`, `valid` and `issues`. The command writes nothing. Exit 0
can mean either a valid `SOW_V1` scope or a complete `LEGACY_FOUR_DOC`
kit alone (`Datasheet.md`, `Specification.md`, `Procedure.md` and
`Guidance.md`). The latter establishes the presence of the four members.
It supplies no current scope or permission to convert.

Exit 1 reports a failed check. Missing production content, an incomplete
kit or a malformed contract is invalid. Only `INIT` may start from confirmed
absence of all production files, with accepted inputs and write authority.
Both forms together are ambiguous unless the separately authorized isolated
conversion supplies `--isolated-migration` and the exact `--migration-authority`
reference bound in the valid candidate. Even then `MIGRATION_DUAL` is
temporary. Preserve historical inputs unchanged. If the reader cannot run,
report the unavailable check and withhold work that relies on validation.

## Required order

1. Identify the accepted source basis and read the actual contract inputs. For
   current `INIT`/`VERIFY`/`REVISE`, a legacy source kit and `_STATUS.md` are not required.
   Preserve/hash existing sources relevant to the operation. `CONVERT` requires
   its complete legacy kit and status source; `REVISE` retains the accepted amendment inputs and, only for an adopted
   legacy lifecycle, its required lifecycle evidence. Do not create
   an absent lifecycle file merely to satisfy this step.
2. In `CONVERT`, run `convert_four_documents_to_scope_of_work.py` only under
   exact accepted path-scoped migration authority. `INIT` is source-grounded
   authoring, `REVISE` edits the existing production contract within its
   `REVISION_SCOPE` (run `validate_scope_of_work.py` on it first; an invalid
   prior contract fails the run), and `VERIFY` is read-only on production
   content.
3. In `CONVERT`, refine the evidence candidate through bounded reasoning
   without removing source markers. In `INIT`, author the production
   `ScopeOfWork.md` directly from accepted decomposition and source evidence;
   there is no evidence candidate to refine. `REVISE` likewise has no evidence
   candidate, mapping, parity or finalization.
4. In `CONVERT`, run `map_scope_of_work_claims.py` and
   `report_scope_of_work_parity.py` independently of the authoring judgment.
   Both tools require `--source-dir` and are structurally conversion-only; they
   are not run under `INIT` or `VERIFY`.
5. In `CONVERT`, run `finalize_scope_of_work.py` into a distinct
   production-candidate path; rerun mapping and parity with
   `--production-scope-of-work` so both bind and verify that exact clean
   artifact. `INIT` has no finalization step: the authored contract is the
   production contract.
6. Run `validate_scope_of_work.py` against the production contract — in
   `CONVERT` the clean finalized candidate produced by step 5, in `INIT` the
   `ScopeOfWork.md` authored in step 3, in `REVISE` the revised contract. Steps 6–8 take the same production
   contract as input in every mode; only how it was produced differs. Under
   `INIT`, add `--require-verification-kind`
   ([usage](#stated-kind-check)).
7. [Derive the checklist](#derive-the-checklist) from that production contract.
8. Run `render_scope_of_work.py` only from that production contract and only
   when a derivative was requested.
9. Run `python3 -B tools/scope_of_work/check_boundary_owner_resolution.py <ScopeOfWork.md> --show-not-checkable`
   for QA item 21. Use `--json <path>` only for an authorized report. The
   check is read-only on the contract and
   mode-agnostic. `UNRESOLVED_OWNER` and `UNDEFINED_CLAIM` are failures.
   `NOT_CHECKABLE` (a per-act exclusion clause) and `NO_CITED_CLAIM` (a
   whole-requirement exclusion citing no claim) are neither passes nor
   failures: both route that requirement to the skill's own boundary-owner QA
   method. `NOT_APPLICABLE` marks a contract outside the `REQ-NNN` grammar.

## Derive the checklist

```sh
python3 -B tools/scope_of_work/derive_review_checklist.py <ScopeOfWork.md>
```

The command reads the validated production contract and prints JSON on
success (exit 0). Use `--output <path>` only for an authorized derivative
outside the inspected inputs. Compare the hash, source lines, every criterion
exactly once in source order and its full text, output and verification
links against the contract. A matrix row assigns **all** its methods to
each criterion in that row. Split rows whose method sets differ when
authorized to edit. An empty review status says nothing about adequacy.
On failure (exit 1) inspect the format, one-line definitions and matrix
links. Never use an old output as the result of a failed invocation.

## Stated-kind check

- **Invocation.** Run `python3 -B tools/scope_of_work/validate_scope_of_work.py <DEL-path>/ScopeOfWork.md --require-verification-kind [--json]` from the selected Library root. Use an absolute target path for a project elsewhere.
- **Inputs.** The production `ScopeOfWork.md`: its `VER-*` one-line definitions and its Output and Evaluation Matrix.
- **Dependencies.** Python 3 only.
- **Outputs.** The validator's usual `PASS` or `FAIL` line and issues, with one further issue for each failing entry. With `--json`, the report also holds `verification_kind`: the number of entries, the number stating a kind, and the identifiers that fail.
- **Write effects.** None.
- **Failure behaviour.** Exit 1 when the contract is invalid or an entry fails, 0 otherwise. Where no `ScopeOfWork.md` can be read, the flag adds nothing to the validator's own result.
- **Limits.**
  - An entry passes when its definition opens with `Executable check`, `Comparison with a named reference` or `Judgment by`, in any letter case; an entry that combines kinds opens with one of them. The kinds are matched as written here: `Executable checks` does not pass.
  - Only the entry's own criteria may come before the kind (`AC-001, executable check (…)`): `AC-*` identifiers that the matrix links to that entry. Any other identifier there fails the entry. Links are read from the rows of the matrix's own table alone, not from fenced code, a quoted row or a later table.
  - It reads every entry, so it is for a contract `INIT` authored and not for one holding entries the run did not write. Without the flag the validator's behaviour and output are unchanged.
  - A stated kind describes the intended examination. It does not show that the check exists, runs or passes.

## Allowed tools

- `tools/scope_of_work/convert_four_documents_to_scope_of_work.py`
- `tools/scope_of_work/finalize_scope_of_work.py`
- `tools/scope_of_work/validate_scope_of_work.py`
- `tools/scope_of_work/map_scope_of_work_claims.py`
- `tools/scope_of_work/report_scope_of_work_parity.py`
- `tools/scope_of_work/derive_review_checklist.py`
- `tools/scope_of_work/render_scope_of_work.py`
- `tools/scope_of_work/check_boundary_owner_resolution.py`

The tools are deterministic and local. They do not use a network or LLM and
do not modify lifecycle state. The converter writes only the evidence
candidate and the finalizer writes only its explicit clean production and
report paths; other report and checklist tools write only their explicit
output paths. Checklist derivation is idempotent and read-only on the production contract; it
fails before output for invalid or unauthorized ambiguous input.

## Disallowed use

- In `CONVERT`, no `--force` unless the brief explicitly authorizes replacement
  in the same isolated candidate workspace.
- No converter use on `ISSUED` without exact human-approved administrative
  representation-replacement authority and bound hashes.
- No `REVISE` on a `CHECKING` or `ISSUED` deliverable, on `LEGACY_FOUR_DOC` or
  `MIGRATION_DUAL`, or without an accepted amendment naming the deliverable.
- No write to legacy production documents or underscore files.
- No HTML tracking as canonical or accepted truth.
- In `CONVERT`, no checklist, HTML rendering, or integration from an
  evidence-rich candidate.
- No removal of legacy readers or compatibility callers.
