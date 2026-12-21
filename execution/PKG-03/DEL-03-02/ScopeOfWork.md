---
schema: chirality-deliverable-sow/v1
deliverable_id: DEL-03-02
package_id: PKG-03
decomposition_basis: execution/_Decomposition/PROJECT_DECOMP.md
project_scope_refs: [SOW-0026, SOW-0076]
package_objective_refs: [OBJ-003, OBJ-005, OBJ-009]
---

# Recovery of the former evaluator

## Purpose and Objective Traceability

A reader can recover the former evaluator and its original grounds from
public history (SOW-0026) and distinguish its transfer from the separate
withdrawal of adherence tools (SOW-0076, I4). The Library runs independently.
The [allocation](../../_Decomposition/PROJECT_DECOMP.md#9-what-changes-and-when)
excludes renewed production under SOW-0035. [PRD](../../../docs/PRD.md)
LIB-08 to LIB-11 and V5 govern recovery and disclosure. Numbered PRD
sections and R references below retain their [earlier meaning](../../../docs/PRD.md#7-passage-to-the-successor).

## Deliverable Definition — Ontology

The **former evaluator** is `tools/undertaking_evaluation/`, with its
`inspect` and `compare` commands, its guide and its tests, and the paired
workflow `workflows/evaluate-repository-change/`.

The **recovery revision** is commit
`a000e2f40f724dcda9f1158cf3c4c3ed4378884c` of the public Library repository,
the last revision that holds the former evaluator. This locality as it stood
at that revision holds the **original contract**, which is the scope the
evaluator was built to, and the **evidence of first use**, which is the
account of what the first implementation supported and of the private pilot
that exercised it.

Chirality Root holds a private copy of the former evaluator's source as
starting material under Root's own commitments. That copy is outside this
deliverable and outside the Library.

- **OUT-004** — The former evaluator, its original contract and its evidence of first use, recoverable from the public repository at the recovery revision. Serves SOW-0026 and OBJ-003, OBJ-005.
- **OUT-005** — A current Library source that holds no repository-change evaluator and depends on none. Its [registry](../../../tools/REGISTRY.md#evaluation) distinguishes that recovery from the adherence holdings of CLM-006. Serves SOW-0026, SOW-0076 and OBJ-003, OBJ-005, OBJ-009.

The original contract numbered its ids from 001 in each kind. Those numbers
keep naming its parts and are not reused; the ids here continue after them.

Boundary:

- **CLM-006** — The public [transfer record](https://github.com/sgttomas/chirality-library/blob/a5357795a0def7b0ee4ae69e45903285807718db/execution/PKG-03/DEL-03-02/Work/EvaluationBasis.md#holding-transfer-and-current-availability) describes retention of `workflows/evaluation-protocol/`, `workflows/evaluation-report/` and `tools/evaluation/` at that revision only. Root requires no continuing retention. DEL-03-05 and Library Agent 0 verify both projects' reconciliation against that record before withdrawal (I4). Each project remains responsible for independent examination without a common report or reader. `workflows/audit-agents/` left with the former evaluator and is outside this scope. DEL-03-01 owns locality tools, DEL-04-02 reflection and DEL-05-01 general recovery routes.

Outside the product: a new importer, measurement, report, case or trial
comparison, workflow or qualification by actual use; restoring the former
evaluator to the current source; and any route by which a Library user is sent
to Root's copy.

## Completion and Reliance Basis — Epistemology

- **REQ-010** — The recovery revision is reachable from the public repository's `main` branch and holds, as they were, the former evaluator's guide, source and tests, the paired workflow, the original contract and the evidence of first use. Source: PRD §3.6, R15.
- **REQ-011** — The current Library source holds no runnable repository-change evaluator. No instruction, skill, workflow, tool, test, catalog or index in it requires the former evaluator, or a Root checkout, Root's runtime or credentials, or adoption of Root's copy. The current source documents a route to the recovery revision where a Library user meets the former evaluator as a holding, and no mention presents the evaluator as current or Root's copy as a route to it. Source: PRD §2.2, §3.6, R15, R17.
- **REQ-012** — The public repository holds none of the pilot's operational records: no raw session record, message body, session identifier or private path. Source: PRD §2.3, R17.

- **AC-007** — In a fresh clone of the public repository, the recovery revision is an ancestor of `main`, and at that revision `tools/undertaking_evaluation/` holds the guide, the package source and its tests, `workflows/evaluate-repository-change/WORKFLOW.md` exists, and `execution/PKG-03/DEL-03-02/` holds the original contract and the evidence of first use; and the files listed at that revision hold none of the pilot's operational records (no raw session record, message body, session identifier or private path). Verify by VER-007.
- **AC-008** — In the current source no tracked file exists under `tools/undertaking_evaluation/`, `workflows/evaluate-repository-change/` or `skills/evaluate-repository-change/`. The skill catalog and index list no `evaluate-repository-change`; no import, command, registered check or instruction step invokes the former evaluator or names a Root checkout, Root's runtime or credentials, or adoption of Root's copy as something a Library user needs; the tool registry's passage on the former evaluator says it was removed and names the recovery revision, and no tracked mention presents it as current or offers Root's copy as a route; and no tracked file holds a pilot operational record. Verify by VER-008.

## Production and Verification Method — Praxeology

Choices that define the product:

- History is kept by Git at one named revision. Nothing of the former
  evaluator is copied forward into the current source, and this scope does not
  quote the original contract.
- The current source points back to the recovery revision; it never points
  across to Root.
- Compare the registry and imports with the earlier tree on each affected
  change. For V5 an independent reviewer repeats the comparisons at the
  reviewed commit, checks CLM-006 against the transfer tree and exercises
  the current edition without either the former evaluator or a sibling checkout.

- **VER-007** — Executable check (observes Git objects at the recovery revision in a fresh clone of the public repository) with judgment by a reader who did not write those files (reads them at the revision for the pilot's operational records): run `git merge-base --is-ancestor a000e2f40f724dcda9f1158cf3c4c3ed4378884c origin/main` and `git ls-tree -r --name-only a000e2f40f724dcda9f1158cf3c4c3ed4378884c -- tools/undertaking_evaluation workflows/evaluate-repository-change execution/PKG-03/DEL-03-02`, compare the listed paths with those AC-007 names, and read the listed files at the revision for raw session records, message bodies, session identifiers and private paths.
- **VER-008** — Executable check (observes the tracked files, the skill catalog and index, and every tracked line that names the former evaluator) with judgment by a reader who did not write those lines (reads each mention for whether it requires the evaluator, presents it as current or offers Root's copy as a route, and reads the tool registry's passage for the removal and the recovery revision), and an executable check (the credential scan, which observes only the patterns it holds): run `git ls-files tools/undertaking_evaluation workflows/evaluate-repository-change skills/evaluate-repository-change`; read `skills/catalog.yaml` and `skills/index.json` for the method name; run `git grep -n -e undertaking_evaluation -e evaluate-repository-change` and read each hit; read the passage on the former evaluator in `tools/REGISTRY.md`; search tracked files for session records and private paths; and run `python3 tools/validation/validate_run_record_leaks.py --base <base> --head <head>` on the change, stating what the scan does not cover. Separately compare the registry's adherence holdings with the public transfer tree in CLM-006. Distinguish retention at transfer from any requirement for continued availability.

## Governing Values and Decisions — Axiology

- **AX-004** — History stays findable without staying alive. Better is fewer steps from any mention of the former evaluator to its exact source and contract: one revision, read with ordinary Git. That may never be gained by restoring the source or its commitments to the current Library, by copying pilot records into the public repository, or by sending a reader to Root's private copy.

## Output and Evaluation Matrix

| Output | Objective refs | Requirement/claim refs | Acceptance refs | Verification refs | Evidence expectation |
|---|---|---|---|---|---|
| OUT-004 | SOW-0026, OBJ-003, OBJ-005 | REQ-010, REQ-012 | AC-007 | VER-007 | Fresh public clone, Git ancestry, inventory and independent reading of the original files for disclosure under LIB-11. |
| OUT-005 | SOW-0026, SOW-0076, OBJ-003, OBJ-005, OBJ-009 | REQ-011, REQ-012, CLM-006 | AC-008 | VER-008 | Independent comparison of current use, registry, tracked files and discovery with the two public revisions under LIB-08. The scan covers only its patterns. |
