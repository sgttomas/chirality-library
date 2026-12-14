---
name: library-tool-registry
description: Choose a Library operation, find its contract and recover earlier tools.
metadata:
  kind: instruction
  surface: tool
---
# Tool registry

Run tools from the Library root unless the linked guide specifies another
directory. Commands operate on the paths supplied to them. Check the
[dependencies](EXTERNAL_TOOLS.md) and the authority to use each operation.
For an earlier project, identify its source edition before applying a tool.
A check that skipped an input cannot establish its adequacy.

## Scaffolding

Use [current preparation](scaffolding/README.md) for numeric package and
deliverable folders. The caller supplies the accepted IDs and names. From
the Library root with zsh, Python 3 and PyYAML, invoke

```sh
zsh tools/scaffolding/scaffold_package.sh --current EXECUTION_ROOT PKG_ID NAME
zsh tools/scaffolding/scaffold_deliverable.sh --current PACKAGE_PATH DEL_ID NAME
```

Existing files are preserved. The deliverable helper creates the initial
declaration only where absent. An empty needs list means none declared yet.
An identity conflict or legacy creation request must fail without writing.
Check the reported path and existing identity before retrying. Use the
[setup method](../workflows/project-setup/WORKFLOW.md) for authoring and
the prepared and authored checks. The unflagged fileset **reader** remains
available for earlier projects.

For existing snapshot procedures, `create_snapshot_folder.sh` takes a tool
root, prefix and label and prints a new folder path. It fails if it cannot
allocate a unique name. `update_latest_pointer.sh` takes a tool root and
snapshot name and overwrites `_LATEST.md`. Verify the snapshot and authority
first. After interruption, inspect the folder and pointer before retrying.

## Query

Deliverable dependency views: `python3 -m tools.deliverables --project <project>
{neighborhood ID|impact ID|touches DIFF|dag-diff TAG|check}`. Reads current
`deliverable.yaml` sources and returns revision-bound JSON facts and unknowns;
no generated register or completion state is written. See
[deliverable queries](deliverables/README.md).

## Software Workflow

Profile-driven deterministic support for WORKING_ITEMS software activations. `tools/software_workflow/software_workflow_common.py` loads and validates the profile; `tools/tools-test-routing.json` is a working example. The former profile contract document is preserved in the private `sgttomas/chirality` repository.

| Name | Language | Purpose | Inputs | Outputs |
|------|----------|---------|--------|---------|
| `select_affected_checks.py` | Python 3 | Map changed project-relative paths to registered checks | profile, paths | JSON check selection and reasons |
| `run_registered_checks.py` | Python 3 | Execute selected profile commands as argument arrays without a shell; optionally own one registered loopback service from automatic port allocation through readiness and guaranteed shutdown | profile, repeated `--check`, `--output` | Normalized JSON evidence; exit 0 PASS / 1 check failure; service setup is check exit 125 |
| `validate_change_scope.py` | Python 3 | Compare explicit or Git-derived changed paths with allowed write roots | repo, repeated `--allowed`, diff or explicit paths | JSON PASS/FAIL scope report |
| `compare_structured.py` | Python 3 | Compare JSON API, schema, or migration artifacts by flattened value path | before, after | JSON added/removed/changed report |
| `verify_generated_manifest.py` | Python 3 | Verify generated files against a path-to-SHA-256 manifest | root, manifest | JSON PASS/FAIL drift report |

Run these commands from `tools/software_workflow/` with UTF-8 JSON inputs.
Both reject duplicate keys and exit 2 for invalid input.

- `python3 compare_structured.py BEFORE AFTER` exits 0 when the comparison
  completes, even with differences. Inspect all three lists. Empty containers
  count, booleans differ from numbers and quoted keys distinguish a literal
  dot from nesting. Fractional numbers use Python float precision.
- `python3 verify_generated_manifest.py ROOT MANIFEST` requires a nonempty
  `files` object mapping relative paths under ROOT to SHA-256 hex digests.
  Exit 1 means a listed file is missing or differs. Exit 0 covers only
  listed files. Compare the inventory separately to detect omissions.

## Validation

| Name | Language | Purpose | Inputs | Outputs |
|------|----------|---------|--------|---------|
| `validate_enum.py` | Python 3 | Validate a value against 24 named enum sets; legacy read values (`TRACKING_MODE` `TRACKED` → `FULL_GRAPH`) are accepted and name their write form | enum_name, value | VALID/INVALID (exit code) |
| `validate_id_format.sh` | zsh | Validate ID against format pattern (PKG, DEL, DEP, SOW, OBJ, MOD, IF, CAT, KTY, SUB) | ID_TYPE, ID_VALUE | VALID/INVALID (exit code) |
| `validate_decomposition_registers.py` | Python 3 | Read-only XRG consistency across Deliverables.csv, ScopeLedger.csv and ContextBudgetQA.csv; preserves scope/package/objective/context checks independently of dependency storage and locality layout. Optional family STR reads the main document's Product Structure, Allocation and Examination and Integrated Path sections against Deliverables.csv | EXECUTION_ROOT, optional --families XRG[,STR], --main-document, --registers-dir, --json, --strict, --max-per-code, --list-checks | Findings with row IDs; exit 0 clean / 1 findings / 2 operational |
| `check_min_viable_fileset.sh` | zsh + Python 3/PyYAML | Check the selected locality structure and identities | `--current [--prepared] DEL_PATH [ACCEPTED_DEL_ID]`; unflagged checks retain legacy metadata requirements | Current preparation requires valid native YAML; authored structure also requires matching ScopeOfWork frontmatter. Substantive contract validation remains separate; no readiness/acceptance claim |
| `check_four_documents.sh` | zsh | Compatibility-only validation of an existing complete `LEGACY_FOUR_DOC`; not a new-initialization route | DELIVERABLE_PATH | PASS/FAIL (exit code) + missing list |
| `scan_deliverable_consistency.py` | Python 3 | Resolve the production format fail-closed and scan the selected contract for missing files, unresolved markers, identity mismatches, and unsourced numeric lines | deliverable_path, format-authority options, [--output-json], [--focus-doc], [--strictness], [--max-findings], [--check-identity], [--check-unsourced-numerics] | JSON report to stdout or file |
| `validate_skill_metadata.py` | Python 3 | Compatibility entrypoint: defaults to workflow metadata validation; explicit historical skill folders retain the old contract | [skills_root], [--json] | PASS/FAIL summary or JSON report |
| `validate_agent_instructions.py` | Python 3 | Validate four-section `AGENT_*.md` role prose, registry types, direct entry, delegation and capability configuration from `agents/registry.json` (absent registry → exit 2) | [agent paths], [--repo-root], [--json] | Findings + summary; exit 0 no errors / 1 errors / 2 operational failure |
| `discover_test_surfaces.py` | Python 3 | Read-only discovery of test surfaces by repository convention across root tools, Chirality app frontend tests, OpenPipeStress Python tests, OpenPipeStress desktop Vitest tests, and OpenPipeStress Rust test attributes | [repo_root], [--json], [--text] | JSON or text report with discovered paths, runner family, suggested command, and generated counts |
| `validate_path_anchors.py` | Python 3 | Validate live agent instruction and executable handoff surfaces for literal machine-local home-dir absolute paths while ignoring archives, run records, generated decomposition/source provenance, exports, and plans | [repo_root], [--json], [--text] | PASS/FAIL text or JSON report; exit 0/1 |
| `validate_candidate_whitespace.py` | Python 3 | Optional local diagnostic: preserve Git whitespace checks for tracked candidates and scan non-ignored, non-binary untracked text candidates for trailing whitespace and surplus terminal blank lines without mutation | `[--repo-root]`, `[--base-ref REF]`, `[--paths PATH ...]`, `[--no-untracked]` | Exact path/line findings; exit 0 clean / 1 findings / 2 operational error |
| `validate_conflict_markers.py` | Python 3 | Detect added unresolved Git conflict markers without blocking cosmetic whitespace | `--base REF`, `[--head REF]` | PASS or conflict diagnostics; exit 0 clean / 1 markers or Git error |


Read the [validation guide](validation/README.md) for repository checks
and the [setup comparison](validation/README.md#setup-cross-checks-xsu).
Identify which pairs were checked before relying on an absence of findings.

## Semantic material

For the [preserved lenses](../preserved/workflows/README.md), run the
applicable Python script in `tools/validation/` with the path of an
existing deliverable. `validate_semantic_matrix.py` examines the matrices,
`validate_lens_register.py` the register, and `validate_p3_disposition.py`
the disposition of warranted items. `validate_semantic_pipeline_scope.py`
also needs Git and a `--step` value to check the changed paths.
Read each script's `--help` for the inputs it supports. Investigate
reported missing files and format mismatches at their original basis.
Do not create historical control files to make a current project pass.

## Deliverable Scope of Work — Active transition

These tools implement the ratified `SOW_V1` contract and transitional
`LEGACY_FOUR_DOC` compatibility. They do not authorize conversion, lifecycle
change, ISSUED replacement, integration, or legacy retirement.

| Name | Language | Purpose | Inputs | Outputs |
|------|----------|---------|--------|---------|
| `scope_of_work/validate_scope_of_work.py` | Python 3 | Resolve `LEGACY_FOUR_DOC`, `SOW_V1`, authorized `MIGRATION_DUAL`, or fail-closed invalid/ambiguous state; validate frontmatter, ordered sections, IDs, references, and matrix | `target`, format-authority options, `[--json]` | PASS/FAIL report; exit 0/1 |
| `scope_of_work/render_scope_of_work.py` | Python 3 | Render validated canonical Markdown into deterministic, source-hash-bound, script-free HTML for on-demand viewing | `source`, `[--output]` | HTML on stdout or at the explicit output path; exit 0/1 |
| `scope_of_work/convert_four_documents_to_scope_of_work.py` | Python 3 | Produce a lifecycle-neutral, lossless candidate from one legacy kit under exact isolated migration authority; ISSUED preparation requires bound source commit/source/status hashes and never satisfies H1; preserves `_STATUS.md` | `--deliverable`, identity/basis/objective fields, grounded output/acceptance/verification text, exact migration authority, optional ISSUED preparation bindings, `[--force]` | Isolated candidate `ScopeOfWork.md`; exit 0/1 |
| `scope_of_work/finalize_scope_of_work.py` | Python 3 | Deterministically externalize migration-only metadata and finalize an evidence-rich candidate into the clean production contract; preserve legacy source text as literal quotations | `--evidence-candidate`, `--output`, `--report` | Clean `ScopeOfWork.md` plus `chirality-sow-finalization/v1` JSON; exit 0/1 |
| `scope_of_work/map_scope_of_work_claims.py` | Python 3 | Emit source-range, source-hash, target-ID, final-target-hash, and migration-disposition mappings from embedded evidence markers; optionally require exact deterministic production finalization | `--scope-of-work`, `[--production-scope-of-work]`, `--source-dir`, `--output-csv` | Deterministic claim-map CSV; exit 0/1 |
| `scope_of_work/report_scope_of_work_parity.py` | Python 3 | Verify source hashes, exact mapped text, line coverage, target IDs, schema validity, and optional exact clean production finalization without changing authoritative inputs | `--scope-of-work`, `[--production-scope-of-work]`, `--source-dir`, `--output-json`, `[--output-md]` | Machine-readable parity JSON and optional Markdown summary; exit 0/1 |
| `scope_of_work/check_boundary_owner_resolution.py` | Python 3 | Deterministic half of the B8 boundary-owner rule: every owner ID excluded by a whole-requirement boundary exclusion is named by a claim that requirement cites; expands `X through Y` deliverable spans, ignores blockquoted source, reports per-act exclusion clauses as `NOT_CHECKABLE` (skill QA territory) and contracts without `REQ-NNN` as out-of-grammar | `target` (contract, deliverable, or tree), `[--json]`, `[--show-not-checkable]` | Findings on stdout, optional JSON report; exit 0/1, 2 operational |
| `scope_of_work/derive_review_checklist.py` | Python 3 | Deterministically compile validated `SOW_V1` `AC-*` definitions in source order without paraphrase, with exact source/matrix binding; fail closed for invalid, legacy-only, or unauthorized dual input | `target`, format-authority options, `[--output]` | Byte-stable `chirality-review-checklist/v1` JSON; source read-only and output-idempotent; exit 0/1 |

## Data applications

The [specification package](../workflows/data-app-spec/WORKFLOW.md) includes
its own [schema projection](../workflows/data-app-spec/formats/PROJECTION.md),
design and specification checks and freezing tool under
`workflows/data-app-spec/tools/`. Run `python3 -I tools/test_check_design.py`
from that package directory to exercise the design checker against mutations.
Read the verdicts as well as the exits. A complete trace can coexist with
blocking gaps.

## Publication

Use the [archive guide](release/README.md) to build or verify a source
edition. The separate readiness helper runs against its specified
repository. Its Python and full profiles depend on that repository's
coordination tests. The Library archive builder does not invoke it.
The [manual renderer](../docs/alignment-manual/README.md) also produces
the [course reading editions](../docs/human-team-courses/MAINTAINING.md).

## Runtime telemetry

| Name | Language | Purpose | Inputs | Outputs |
|------|----------|---------|--------|---------|
| `workflow_runtime/runtime_telemetry.py` | Python 3 | Append concurrency-safe, run-contained session/check/retry/remediation events and summarize durations, failure categories, reason codes, and native context-occupancy availability without inferring missing telemetry | `record` or `summarize`, `--run-root`, stable event/session/instance IDs, event type/outcome, optional package/member/attempt/reason/token fields | `RUNTIME_EVENTS.jsonl`, `RUNTIME_SUMMARY.json`; exit 0 complete / 1 incomplete session pairs / 2 invalid or operational input |

## Evaluation

The former repository-change evaluator and its paired workflow were
removed. Recover the [original tools](https://github.com/sgttomas/chirality-library/tree/a000e2f40f724dcda9f1158cf3c4c3ed4378884c/tools/undertaking_evaluation)
and [contract and first-use evidence](https://github.com/sgttomas/chirality-library/tree/a000e2f40f724dcda9f1158cf3c4c3ed4378884c/execution/PKG-03/DEL-03-02)
at `a000e2f40f724dcda9f1158cf3c4c3ed4378884c`.
[The recovery scope](../execution/PKG-03/DEL-03-02/ScopeOfWork.md)
states what remains.

The separate adherence workflows and `tools/evaluation/` were still present
at the [transfer revision](https://github.com/sgttomas/chirality-library/tree/a5357795a0def7b0ee4ae69e45903285807718db).
Those tools, `evaluation-protocol` and `evaluation-report` left the offering
in 4.0.0. Each project examines its own work against its criteria. No
common report or reader is required.

## Role registry and workflow runtime (D-GOV-41)

- `tools/workflow_runtime/resolve_workflow.py`: explicit workflow and method resolution, selected context fingerprints and independent policy intersections.
- `tools/workflow_runtime/normalize_brief.py`: structured inline/file brief normalization and explicit writable-root containment; imported by the resolver.
- `tools/validation/validate_workflow_metadata.py`: workflow entrypoint and optional execution-policy validation.
- `tools/validation/validate_agent_instructions.py`: canonical role registry (four core roles plus opt-in INTERLOCUTOR) and four-section instruction validation; requires `agents/registry.json`.
- `tools/validation/validate_skill_metadata.py`: compatibility CLI; defaults to the workflow validator, while explicit historical skills directories use historical validation.

For invocation and returned policy semantics, see `tools/workflow_runtime/README.md`.


### Historical tool inputs

The [frozen campaign brief](pdf2md/PILOT_ORCHESTRATOR_BRIEF.md) preserves
its original instructions and parameters as evidence. It confers no
authority to launch work. To reproduce earlier operations consult
[Library 3.11.0](https://github.com/sgttomas/chirality-library/releases/tag/library-v3.11.0)
with its own dependencies. For the exact last integrated sources before
the reduction, including later publication-tool annotations, see the
[previous tool tree](https://github.com/sgttomas/chirality-library/tree/ec3f0bdf8d03fee36f35c3d85dd65eb1d8c4448f/tools).
See the [migration guide](../workflows/README.md#moving-from-3110-to-400)
for the change to callers, skills and workflows.
