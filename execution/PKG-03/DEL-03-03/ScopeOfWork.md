---
schema: chirality-deliverable-sow/v1
deliverable_id: DEL-03-03
package_id: PKG-03
decomposition_basis: execution/_Decomposition/PROJECT_DECOMP.md
project_scope_refs: [SOW-0003, SOW-0009, SOW-0024, SOW-0041, SOW-0051, SOW-0065, SOW-0066, SOW-0068, SOW-0074, SOW-0075]
package_objective_refs: [OBJ-001, OBJ-002, OBJ-005, OBJ-007, OBJ-008]
---

# Selection from identified sources

## Purpose and Objective Traceability

A reader can find a method, identify its origin and inspect the files
selected for a role. A project can supply its own skill
even when the Library bundles none. A missing resource or conflicting
name must be visible before anyone relies on the selection.

The [decomposition](../../_Decomposition/PROJECT_DECOMP.md#interface-register)
assigns MOD-06 and MOD-07, IF-09 through IF-13, here. The
[PRD](../../../docs/PRD.md) calls for traceable discovery and independent
use (LIB-01, LIB-03, LIB-09, V1), continuity through reduction (LIB-07,
LIB-08, V5) and protection of affected readers (LIB-10, V6).

## Deliverable Definition — Ontology

- **OUT-001** — Role, workflow and skill metadata validators, catalog schema, generator, generated index and contract fixtures.
- **OUT-002** — Brief normalization and single-root resolution, with the selected sources, digests and effective restrictions.
- **OUT-003** — The discovery contract for readers combining project, user and bundled sources. A method's identity includes `source`, `sourceRootId`, `kind` and `name`.
- **OUT-004** — Command guidance and regression cases covering selection, failures, recovery and compatibility.

DEL-01-01 chooses navigation and owns the catalog content. DEL-02-01
sets role meanings, registry values and authoring rules. Package owners
supply instructions and resources. DEL-03-05 coordinates withdrawals.
DEL-05-01 examines named consumers. Each host decides presentation and
enforces permissions. An index supports discovery. The selected files
establish what a method says.

## Completion and Reliance Basis — Epistemology

- **REQ-001** — Give shared eligibility decisions one definition. Validate registry descriptors against role text and authority limits. Check package identity, metadata, execution policy, commands and containment, including resolved links. Preserve the documented legacy reading of omitted role lists.
- **AC-001** — Validators reject conflicting role identities or authority limits, malformed metadata, invalid commands and escaping resources. Validators, generator and resolver agree on eligibility for valid packages. Without a companion the four core roles inherit eligibility. An empty list admits none. INTERLOCUTOR always requires explicit inclusion. A companion must name roles for authoring. Legacy resolution preserves documented omission behaviour. Duplicate or malformed roles cannot silently produce conflicting decisions.
- **REQ-002** — Regenerate the index from the assembled catalog and canonical package sources. A flat document alone supplies no package. Check freshness, source identity, navigation and completeness in both directions.
- **AC-002** — `build_workflow_index.py --check` rejects a missing or stale index without rewriting it. The transition index offers exactly the LIB-07 workflows with their required resources and no bundled skills. Every retained package remains usable. Every retired identity fails as unknown without redirection. The three preserved lenses remain retrievable under `preserved/workflows/` and absent from active discovery and direct resolution, even without an index.
- **REQ-003** — Keep validation, indexing and selection available for locally supplied and future skills. Preserve read-only checks for earlier skill formats.
- **AC-003** — With zero skills bundled, a supplied skill validates, appears under its actual origin and resolves with its resources and restrictions. Explicit historical checks accept a complete earlier package and reject invalid, incomplete, ambiguous or unauthorized mixed inputs without conversion or changes to either tree.
- **REQ-004** — Preserve original and normalized brief fields, method order, selected origin, explicit resources and policy intersections. Selection launches no agent, executes no selected command and grants no permission.
- **AC-004** — Resolution identifies the role, methods, files actually read, hashes, bindings and permitted targets. Wrong origins, unknown or ineligible methods, missing or escaping resources, contradictory paths and unbound commands fail. A denied command is reported as denied. The resolver neither runs it nor enforces the denial. Input hashes alone make no claim of delivery to an agent.
- **REQ-005** — A combining reader following the discovery contract exposes all qualified collisions and the selected candidate in project, user, bundled precedence. A malformed higher-priority entry blocks unqualified selection.
- **AC-005** — A reader can see both origins of a valid collision and choose by qualified identity. Corrupting the higher entry never silently selects the lower one. Without an identified combining reader or independent fixture exercising that exchange, combined behaviour remains unverified (I5).
- **REQ-006** — Give each operation's invocation, prerequisites, inputs, outputs, effects, failures, limits and recovery. Preserve ordinary local use and keep credentials and private material out of guides, fixtures and results.
- **AC-006** — An independent reader can run the documented commands on an extracted tree with declared dependencies alone and reproduce the stated outputs, writes and failures. Missing resources or prerequisites lead to an actionable next step. Direct inspection claims neither normalized policy nor verification of unexamined sources.
- **REQ-007** — Before changing navigation, try the proposed representation through generation, resolution and affected readers. Apply LIB-10 whenever a named consumer's interface or its inputs change, even without a release claim.
- **AC-007** — Each affected use identifies the exact candidate and consumer revision, the maintained reader or fixtures exercised and the result or evidence gap. If compatibility is unresolved or broken, hold the affected change until a supported path or coordinated adapter exists. Continue unaffected work. A one-root trial or general discovery fixture cannot discharge a consumer comparison.

## Production and Verification Method — Praxeology

Try the representation on copies before DEL-01-01 changes production
navigation. Keep earlier content readable or integrate reader and content
together. Regenerate once from the assembled sources and recheck the combined
selection. Preserve earlier readings when versioning the registry or
index. Change the package contract with authoring and the resolver with
its input contracts.

- **VER-001** — Executable check of eligibility and validation across both readers and the standalone validators. Run `validate_agent_instructions.py`, `validate_workflow_metadata.py` and `validate_skill_metadata.py` on applicable sources, including a missing registry and an invalid package description. Vary registry and role text, authority, duplicate keys, absent companions, omitted, empty, duplicate, malformed and explicit role lists, commands and escaping links. Before changing either reader, compare omissions with the named reference in the [resolver guide](../../../tools/workflow_runtime/README.md).
- **VER-002** — Comparison with a named reference, the [LIB-07 selection and reviewed catalog](../../../docs/PRD.md#lib-07--support-work-from-intent-through-change) and LIB-08 dispositions, with an executable check of generation and resolution. Partition the 70 original names and five skills independently. Compare generated and discovered identities and resources both ways, try stale and missing indexes, resolve each name directly with and without the index, load retained steps and follow the guide to all three preserved packages and resources.
- **VER-003** — Executable check on separate roots with no bundled skill and a supplied local skill. Validate, rebuild, resolve and inspect origin, resources and policy. Run the explicit historical skill validator with `--legacy-task-contract` on fixed complete, partial and conflicting earlier packages. Compare paths and bytes before and after inspection.
- **VER-004** — Executable check of resolver JSON, exits and effects against independently prepared briefs, input hashes and role, method, host and brief restrictions. Try ordered and repeated selections, foreign origins, missing files, path escapes, binding conflicts, absent write authority and a denied command. Check the intersection, explicit denial and absence of command effects or agent launch.
- **VER-005** — Executable check through an identified multi-origin reader or independent fixture. Collide names across project, user and bundled roots, inspect exposed identities, vary the winning root and break the higher-priority package. Check qualified choices and blocked unqualified fallback at the caller.
- **VER-006** — Judgment by an independent reader following each command in the guides, including the resolver denial case, in a clean export without Git, siblings, credentials or network. Compare effects and exits with the guide, remove prerequisites in turn and try recovery. Use an executable check for credential patterns on public inputs and report coverage gaps.
- **VER-007** — Judgment by the integration owner comparing changed material and actual callers with DEL-05-01's change-specific reader evidence. Inspect the trial before navigation changes and the assembled result afterwards. Exercise an incompatible case and confirm the hold or working alternative.

## Governing Values and Decisions — Axiology

Prefer fewer independent interpretations of eligibility and fewer steps
to identify a source. Preserve every origin, restriction, documented
compatibility case and limit of the evidence.

## Output and Evaluation Matrix

| Output | Objective refs | Requirement/claim refs | Acceptance refs | Verification refs | Evidence expectation |
|---|---|---|---|---|---|
| OUT-001 | SOW-0051, SOW-0065, OBJ-001, OBJ-002, OBJ-007 | REQ-001 | AC-001 | VER-001 | Role decisions by input, including the reason for the legacy exception. |
| OUT-001 | SOW-0051, SOW-0065, SOW-0066, SOW-0075, OBJ-001, OBJ-002, OBJ-005, OBJ-008 | REQ-002 | AC-002 | VER-002 | Source inventory beside generated entries, direct results, recovered lenses and missing resources. |
| OUT-001 | SOW-0068, SOW-0074, OBJ-002, OBJ-005, OBJ-007 | REQ-003 | AC-003 | VER-003 | Local skill identity and historical outcomes with unchanged inspected inputs. |
| OUT-002 | SOW-0003, SOW-0041, SOW-0051, OBJ-001, OBJ-002, OBJ-007 | REQ-004 | AC-004 | VER-004 | Source digests, effective restrictions, failures and observed non-execution. |
| OUT-003 | SOW-0003, SOW-0041, SOW-0065, OBJ-001, OBJ-005, OBJ-007 | REQ-005 | AC-005 | VER-005 | Combining reader identity, candidates visible to the caller and choice or refusal. |
| OUT-004 | SOW-0009, SOW-0024, SOW-0041, OBJ-001, OBJ-002, OBJ-005, OBJ-007 | REQ-006 | AC-006 | VER-006 | Guide compared with actual operation, omissions and usable recovery. |
| OUT-004 | SOW-0065, SOW-0066, SOW-0068, SOW-0075, OBJ-002, OBJ-005 | REQ-007 | AC-007 | VER-007 | Exact reader results, remaining gaps, supported path or hold for each changed use. |
