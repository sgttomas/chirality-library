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

## Decomposition and setup cross-checks

Both tools are read-only and report-only: exit 0 with no errors, 1 with
findings (`--strict` counts warnings), 2 when an input is unusable.
`--list-checks` prints each check code with the rule it holds.

`validate_decomposition_registers.py <EXECUTION_ROOT>` checks a decomposition
before its checkpoints. Family `XRG`, the default, cross-checks
`Deliverables.csv`, `ScopeLedger.csv` and `ContextBudgetQA.csv`. Family `STR`
(`--families XRG,STR --main-document <path>`) reads the main document's
Product Structure, Allocation and Examination and Integrated Path sections
against `Deliverables.csv`. A section is found by its heading text at any
level, whatever number leads it; a Deliverable is named by its identifier or
within a span of one Package (`DEL-01-01`–`DEL-01-03`), and a landing is read
as `MOD-NN` followed by its mark. Without `--main-document`, STR takes the one
Markdown file in the register folder that holds such a heading, and exits 2
when there is not exactly one. A check STR could not make is a `STR-004`
warning, never a pass.

`validate_setup_crosschecks.py <EXECUTION_ROOT>` (family `XSU`) checks setup's
files once scopes and needs are authored: each `ScopeOfWork.md` frontmatter
and each `deliverable.yaml` under `PKG-*/DEL-*` against `Deliverables.csv`
and the main document's Allocation section. It reads an order only where
Allocation writes DeliverableIDs joined by `>` or `->`, and compares a
`PhaseHint` only where it opens with a number; its summary counts the orders
read and the needs and pairs it did not compare. It parses needs with the
`tools.deliverables` reader and needs PyYAML.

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
