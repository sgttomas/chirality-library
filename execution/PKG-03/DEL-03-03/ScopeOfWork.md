---
schema: chirality-deliverable-sow/v1
deliverable_id: DEL-03-03
package_id: PKG-03
decomposition_basis: execution/_Decomposition/PROJECT_DECOMP.md
project_scope_refs: [SOW-0003, SOW-0009, SOW-0024, SOW-0041, SOW-0051, SOW-0065, SOW-0066, SOW-0068, SOW-0074, SOW-0075, SOW-0082]
package_objective_refs: [OBJ-001, OBJ-002, OBJ-003, OBJ-005, OBJ-007, OBJ-008]
---

# Selection from identified sources

## Purpose and Objective Traceability

A reader can find a method, identify its origin and inspect the files
selected for a role. A project can supply its own skill
even when the Library bundles none. A missing resource or conflicting
name must be visible before anyone relies on the selection.

The [decomposition](../../_Decomposition/PROJECT_DECOMP.md#interface-register)
assigns MOD-06, MOD-07 and MOD-22 and their interfaces IF-09 through
IF-13 and IF-30 here. The
[PRD](../../../docs/PRD.md) calls for traceable discovery and independent
use (LIB-01, LIB-03, LIB-09, V1), continuity through reduction (LIB-07,
LIB-08, V5) and protection of affected readers (LIB-10, V6).

Under SOW-0082 a maintainer can distinguish a deliberate local choice
from an upstream change and detect a lost restriction (OBJ-003, OBJ-005
and OBJ-007). [LIB-15](../../../docs/PRD.md#lib-15--use-and-adapt-a-complete-skill)
and V8 govern comparison of the complete packages.

## Deliverable Definition — Ontology

- **OUT-001** — Role, workflow and skill metadata validators, catalog schema, generator, generated index and contract fixtures. Include both the earlier selection and the populated skill offering, with identified evidence of the expected execution policy.
- **OUT-002** — Brief normalization and single-root resolution, with the selected sources, digests and effective restrictions. Include the correspondence to the earlier identity and a refusal or recovery explanation where the requested selection cannot be established.
- **OUT-003** — The discovery contract for readers combining project, user and bundled sources. A method's identity includes `source`, `sourceRootId`, `kind` and `name`. Distinguish revisions, earlier paths and deliberate variations of the same name.
- **OUT-004** — Command guidance and regression cases covering selection, failures, recovery and compatibility. Exercise both forms of selection, the comparison command and prior editions.
- **OUT-005** — A repeatable, read-only comparison of a local variation, the proposed source and the predecessor when available. MOD-22 offers IF-30 under SOW-0082.

DEL-01-01 chooses navigation and owns the catalog content. DEL-02-01
sets role meanings, registry values and authoring rules. Package owners
supply instructions and resources. DEL-03-05 coordinates withdrawals.
DEL-05-01 examines named consumers and owns interpretation and adoption
guidance. DEL-03-06 owns the V8 trial on an enabled host. DEL-05-04
examines the assembled conversion. Each host decides presentation and
enforces permissions. An index supports discovery. The selected files
establish what a method says.

## Completion and Reliance Basis — Epistemology

- **REQ-001** — Give shared eligibility decisions one definition. Validate registry descriptors against role text and authority limits. Check package identity, metadata, execution policy, commands and containment, including resolved links. Preserve the documented legacy reading of omitted role lists. For a converted Library source verify its explicit role, tool and command limits against the identified source or a trusted binding. Use the same decision in generation and direct resolution, including without an index. Do not turn restrictions into tool pre-approvals.
- **AC-001** — Validators reject conflicting role identities or authority limits, malformed metadata, invalid commands and escaping resources. Validators, generator and resolver agree on eligibility for valid packages. For earlier packages legitimately without a companion, the four core roles inherit eligibility. Keep independent local skills distinct from verified conversions. An empty list admits none. INTERLOCUTOR always requires explicit inclusion. A companion must name roles for authoring. Legacy resolution preserves documented omission behaviour. Duplicate or malformed roles cannot silently produce conflicting decisions. Loss of an expected companion, command limit or eligibility statement cannot widen selection. Without a trustworthy correspondence, allow inspection but withhold the affected conversion. A name alone cannot identify an unmarked local copy. A new or converted Library skill must use string keys and values in Agent Skills metadata and grant no `allowed-tools` pre-approval. Withhold a violating package from verified selection even when its original restrictions remain intact.
- **REQ-002** — Regenerate the index from the assembled catalog and canonical package sources. A flat document alone supplies no package. Check freshness, source identity, navigation and completeness in both directions. Integrate the generator and both selection cases before or with the first populated index. Preserve inactive names and the earlier source for each supported use.
- **AC-002** — `build_workflow_index.py --check` rejects a missing or stale index without rewriting it. The earlier index retains its exact LIB-07 set of 21 readable workflows with their resources and zero bundled skills. The new selection includes all 21 as independently selectable skills with complete resources or verifiable prerequisites. A duplicated entry cannot substitute for a missing one. Every retained package remains usable. Every retired identity fails as unknown without redirection. The three preserved lenses remain retrievable under `preserved/workflows/` and absent from active discovery and direct resolution, even without an index. Entries identify the origin and distinguish a skill from an earlier instruction and an executable definition. Saving or discovering a skill never registers or activates a workflow.
- **REQ-003** — Keep validation, indexing and selection available for locally supplied and future skills. Preserve read-only checks for earlier skill formats. Exercise the same local choice alongside the new bundled skills. Keep drafts outside discovery until the person chooses the destination.
- **AC-003** — With zero skills bundled, a supplied skill validates, appears under its actual origin and resolves with its resources and restrictions. Explicit historical checks accept a complete earlier package and reject invalid, incomplete, ambiguous or unauthorized mixed inputs without conversion or changes to either tree. Both populations retain the intended local variation and its restrictions. Declining the variation leaves the earlier source and its readers available.
- **REQ-004** — Preserve original and normalized brief fields, method order, selected origin, explicit resources and policy intersections. Selection launches no agent, executes no selected command and grants no permission. Interpret a legacy Workflow selection on its earlier terms. Preserve access to the earlier source or give a recovery explanation. Never silently substitute a program or another method.
- **AC-004** — Resolution identifies the role, methods, files actually read, hashes, bindings and permitted targets. Wrong origins, unknown or ineligible methods, missing or escaping resources, contradictory paths and unbound commands fail. A denied command is reported as denied. The resolver neither runs it nor enforces the denial. Input hashes alone make no claim of delivery to an agent. Qualified and unqualified earlier selections reach the intended instructions or an explicit failure or recovery route. A retired name remains unknown. Distinguish the resolved inputs, material actually supplied where observable and host enforcement.
- **REQ-005** — A combining reader following the discovery contract exposes all qualified collisions and the selected candidate in project, user, bundled precedence. A malformed higher-priority entry blocks unqualified selection. Keep the source and local variation distinguishable when a participant inspects or revisits a selection.
- **AC-005** — A reader can see both origins of a valid collision and choose by qualified identity. Corrupting the higher entry never silently selects the lower one. Without an identified combining reader or independent fixture exercising that exchange, combined behaviour remains unverified (I5). The recipient can identify a local variation alongside a bundled namesake after reopening the work. Unobservable delivery remains unconfirmed.
- **REQ-006** — Give each operation's invocation, prerequisites, inputs, outputs, effects, failures, limits and recovery. Preserve ordinary local use and keep credentials and private material out of guides, fixtures and results.
- **AC-006** — An independent reader can run the documented commands on an extracted tree with declared dependencies alone and reproduce the stated outputs, writes and failures. Missing resources or prerequisites lead to an actionable next step. Direct inspection claims neither normalized policy nor verification of unexamined sources.
- **REQ-007** — Before changing navigation, try the proposed representation through generation, resolution and affected readers. Apply LIB-10 whenever a named consumer's interface or its inputs change, even without a release claim.
- **AC-007** — Each affected use identifies the exact candidate and consumer revision, the maintained reader or fixtures exercised and the result or evidence gap. If compatibility is unresolved or broken, hold the affected change until a supported path or coordinated adapter exists. Continue unaffected work. A one-root trial or general discovery fixture cannot discharge a consumer comparison.

- **REQ-008** — Compare content, resources, dependencies and effective restrictions using the package decision under IF-10 and resolution under IF-12 for each available source. Expose the basis, coverage and limits to the adopting practitioner. Leave all sources, permissions and adoption records unchanged.
- **AC-008** — A caller can distinguish a deliberate local difference from an upstream change where history supports it. Without the predecessor, compare the remaining two sources without attributing historical change. Distinguish missing or ambiguous mappings, absent policy evidence, failed or partial comparisons, zero comparisons and complete agreement. Changing only a resource or an effective restriction is visible.

## Production and Verification Method — Praxeology

Try the representation on copies before DEL-01-01 changes production
navigation. Keep earlier content readable or integrate reader and content
together. Regenerate once from the assembled sources and recheck the combined
selection. Preserve earlier readings when versioning the registry or
index. Change the package contract with authoring and the resolver with
its input contracts.

- **VER-001** — Executable check of eligibility and validation across both readers and the standalone validators. Run `validate_agent_instructions.py`, `validate_workflow_metadata.py` and `validate_skill_metadata.py` on applicable sources, including a missing registry and an invalid package description. Vary registry and role text, authority, duplicate keys, absent companions, omitted, empty, duplicate, malformed and explicit role lists, commands and escaping links. Before changing either reader, compare omissions with the named reference in the [resolver guide](../../../tools/workflow_runtime/README.md). Omit the restrictive companion from project-setup and contrast a source legitimately without one. Also remove the provenance, alter one command limit and rebuild an index. Test both indexed and direct reads. Compare against the independent expected source, never the regenerated declaration alone. Compare two otherwise identical copies with a command restriction intact. Mirror the restricted command into an `allowed-tools` pre-approval in one copy. Separately try a pre-approval for another tool and a nested `metadata.upstream` object. Verify refusal of each offending copy at validation for Library use, index generation and direct selection, including without an index. Confirm that the control retains its restrictions. Exercise the legacy read-only inspection separately without changing either source.
- **VER-002** — Comparison with a named reference, the [LIB-07 selection and reviewed catalog](../../../docs/PRD.md#lib-07--support-work-from-intent-through-change) and LIB-08 dispositions, with an executable check of generation and resolution. Partition the 70 original names and five skills independently. Compare generated and discovered identities and resources both ways, try stale and missing indexes, resolve each name directly with and without the index, load retained steps and follow the guide to all three preserved packages and resources. Run the catalog inventory and the with-index and without-index resolution checks against their applicable populations. Preserve the earlier empty-skill assertions on the earlier basis. Try a populated selection with a duplicate masking an omission, a changed support file and a minimal skill missing the Library header. Check status and resources through the actual readers. Before saving, compare the resolved paths of the skill, companions and generated files with the identified host’s loader roots. Try a proposed path through a link into a watched directory and reject the overlap without writing. Check saving and discovery against the authorized Q6 observations from DEL-03-06 on the same build and layout, including evaluation, registration, triggers and starts. Without them leave host behaviour unverified.
- **VER-003** — Executable check on separate roots with no bundled skill and a supplied local skill. Validate, rebuild, resolve and inspect origin, resources and policy. Run the explicit historical skill validator with `--legacy-task-contract` on fixed complete, partial and conflicting earlier packages. Compare paths and bytes before and after inspection. Repeat with bundled skills present. Check a private draft before and after permission, retain a variation across a fresh session, then decline it and recover the original.
- **VER-004** — Executable check of resolver JSON, exits and effects against independently prepared briefs, input hashes and role, method, host and brief restrictions. Try ordered and repeated selections, foreign origins, missing files, path escapes, binding conflicts, absent write authority and a denied command. For scope-of-work omit the `{scope_path}` binding and separately remove a required shared tool. Check refusal of each unsafe use, the missing prerequisite and recovery with both restored. Check the intersection, explicit denial and absence of command effects or agent launch. Try bare and source-qualified scope-change and project-setup-retained. Check selection and recovery separately from the enabled-host non-launch evidence supplied by DEL-03-06 under Q6.
- **VER-005** — Executable check through an identified multi-origin reader or independent fixture. Collide names across project, user and bundled roots, inspect exposed identities, vary the winning root and break the higher-priority package. Check qualified choices and blocked unqualified fallback at the caller. Repeat after changing only a resource in a namesake and after reopening. Inspect the selected bytes separately from any claim of delivery.
- **VER-006** — Judgment by an independent reader following each command in the guides, including the resolver denial case, in a clean export without Git, siblings, credentials or network. Compare effects and exits with the guide, remove prerequisites in turn and try recovery. Use an executable check for credential patterns on public inputs and report coverage gaps. Include the comparison command, its two-source fallback, partial coverage and recovery without writes.
- **VER-007** — Judgment by the integration owner comparing changed material and actual callers with DEL-05-01's change-specific reader evidence. Inspect the trial before navigation changes and the assembled result afterwards. Exercise an incompatible case and confirm the hold or working alternative. Check IF-30 inputs and outputs and the earlier and populated selection paths wherever a named consumer uses them. Keep a pin refusal separate from evidence about the proposed format.

- **VER-008** — Comparison with a named reference, the prior source, local adaptation and proposed replacement supplied for the comparison method under LIB-15. Exercise the command with independently known differences in text, resources, command targets and role eligibility. Vary the effective policy with identical entry files. Remove the predecessor, omit both provenance and a restriction, introduce an ambiguous match and compare empty, failed, partial and equal selections. Inspect identities, coverage, reported differences, limits, exits and before-and-after bytes, including the adoption record. Have the recipient identify what remains unknowable.

## Governing Values and Decisions — Axiology

Prefer fewer independent interpretations of eligibility and fewer steps
to identify a source. Preserve every origin, restriction, documented
compatibility case and limit of the evidence.

## Output and Evaluation Matrix

| Output | Objective refs | Requirement/claim refs | Acceptance refs | Verification refs | Evidence expectation |
|---|---|---|---|---|---|
| OUT-001 | SOW-0051, SOW-0065, OBJ-001, OBJ-002, OBJ-007 | REQ-001 | AC-001 | VER-001 | Role and command limits by input, including rejected pre-approval and the separate legacy reading. |
| OUT-001 | SOW-0051, SOW-0065, SOW-0066, SOW-0075, OBJ-001, OBJ-002, OBJ-005, OBJ-008 | REQ-002 | AC-002 | VER-002 | Earlier and populated selections checked for inventory, navigation, resources, direct use, retirement and recovery. Placement compared separately from observed host effects. |
| OUT-001 | SOW-0068, SOW-0074, OBJ-002, OBJ-005, OBJ-007 | REQ-003 | AC-003 | VER-003 | One local skill exercised under both selections and historical kits inspected without conversion. |
| OUT-002 | SOW-0003, SOW-0041, SOW-0051, OBJ-001, OBJ-002, OBJ-007 | REQ-004 | AC-004 | VER-004 | Source digests, effective restrictions, failures and observed non-execution. |
| OUT-003 | SOW-0003, SOW-0041, SOW-0065, OBJ-001, OBJ-005, OBJ-007 | REQ-005 | AC-005 | VER-005 | Combining reader identity, candidates visible to the caller and choice or refusal. |
| OUT-004 | SOW-0009, SOW-0024, SOW-0041, OBJ-001, OBJ-002, OBJ-005, OBJ-007 | REQ-006 | AC-006 | VER-006 | Guide compared with actual operation, omissions and usable recovery. |
| OUT-004 | SOW-0065, SOW-0066, SOW-0068, SOW-0075, OBJ-002, OBJ-005 | REQ-007 | AC-007 | VER-007 | Exact reader results, remaining gaps, supported path or hold for each changed use. |
| OUT-005 | SOW-0082, OBJ-003, OBJ-005, OBJ-007 | REQ-008 | AC-008 | VER-008 | Known two- and three-source differences, uncertain attribution, no false match and unchanged sources. |
| OUT-005 | OBJ-007 | REQ-006 | AC-006 | VER-006 | Independent comparison command use, failure and recovery in a clean extraction. |
| OUT-005 | OBJ-005 | REQ-007 | AC-007 | VER-007 | Affected consumer comparison or explicit hold for the operation. |
