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

A reader can select a skill for a role, identify its origin and inspect
the files and restrictions it brings. A project can offer a local skill
alongside a bundled one. Expose a missing resource or conflicting name
before anyone relies on the selection.

The [interface register](../../PRODUCT_STRUCTURE.md#interface-register)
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

- **OUT-001** — Role and skill validators, catalog schema, integrity evidence, generated skill index and contract fixtures. Each method has a single maintained entry at `skills/<name>/SKILL.md` with an explicit `execution.json` and its required resources.
- **OUT-002** — Brief normalization and single-root skill resolution with selected sources, digests, bindings, effective restrictions and an explanation when a selection fails.
- **OUT-003** — The discovery contract for readers combining project, user and bundled origins. Each root supplies its own `skills/` collection. Identity comprises `source`, `sourceRootId`, `kind` and `name`. Distinguish revisions and deliberate variations of the same name.
- **OUT-004** — Command guidance and regression cases for skill selection, comparison, exclusions and failures.
- **OUT-005** — A repeatable, read-only comparison of a local skill variation, the proposed skill and the baseline skill when available. MOD-22 offers IF-30 under SOW-0082.

DEL-01-01 chooses navigation and owns the catalog content. DEL-02-01
sets role meanings, registry values and authoring rules. Package owners
supply instructions and resources. DEL-03-05 coordinates withdrawals.
DEL-05-01 examines named consumers and owns interpretation and adoption
guidance. DEL-03-06 owns the V8 trial on an enabled host. DEL-05-04
examines the assembled conversion. Each host decides presentation and
enforces permissions. An index supports discovery. The selected files
establish what a method says.

## Completion and Reliance Basis — Epistemology

- **REQ-001** — Give shared eligibility decisions one definition. Validate registry descriptors against role text and authority limits. Check skill identity, metadata, commands, dependencies, execution policy and containment, including resolved links. Verify bundled instructions, resources, bindings and limits against `skills/integrity.json` from the trusted Library revision, outside the editable package. Identify local skills independently under their own catalogs. Apply the same rules at validation, generation and direct resolution, including without an index.
- **AC-001** — Reject conflicting role identities or authority limits, malformed metadata, invalid commands, escaping resources and duplicate keys. Each package names eligible roles explicitly in `execution.json`. An empty list admits none. INTERLOCUTOR requires explicit inclusion. Missing, duplicate or malformed role entries cannot grant access. A skill uses string keys and values in its Agent Skills metadata and grants no `allowed-tools` pre-approval. Losing a companion, resource or restriction prevents verified use. A copy cannot establish its source or justify a wider policy by its name or a regenerated index. Keep independent local skills distinct from verified Library packages.
- **REQ-002** — Generate `skills/index.json` from `skills/catalog.yaml` (`chirality-skill-catalog/v1`) and the complete skill packages. Check freshness, integrity, origin, navigation and coverage both ways. Keep preserved research and executable definitions outside discovery. Distinguish a skill from an executable workflow.
- **AC-002** — `build_skill_index.py --check` rejects a missing or stale index without writing. The v5.0.0 index uses `chirality-skill-index/v1` and identifies exactly the 21 LIB-07 skills under `chirality-library`, source `bundled`, kind `skill`. Each skill resolves independently with required resources or verifiable prerequisites. A duplicate cannot mask an omission. Retired names fail as unknown without redirection. The three lenses under `preserved/workflows/` stay outside discovery and direct resolution, even without an index. Saving or discovering a skill never registers or activates a workflow.
- **REQ-003** — Support validation, indexing and selection of independently supplied and future skills. Keep private drafts outside discovery until the person chooses a destination. Supply no reader for earlier method formats.
- **AC-003** — A local skill validates, appears under its actual origin and resolves with its own resources and restrictions. The recipient can decline registration or retain a distinct local variation across sessions. Earlier workflow and task-skill layouts confer no selection. Inspection and refusal leave the inputs unchanged.
- **REQ-004** — Preserve original and normalized brief fields, method order, selected origin, explicit resources and policy intersections. Accept `Skill: <name>`, `--skill` and `--method` with skill references, including qualified choices. Reject obsolete selectors, kinds and roots without substitution. Resolution launches no agent, runs no selected command and grants no permission.
- **AC-004** — Resolution identifies the role, methods, files read, hashes, bindings and permitted targets. Wrong origins, unknown or ineligible skills, missing or escaping resources, contradictory paths and unbound commands fail. An explicit denial remains visible. The resolver neither runs the command nor enforces denial. A valid skill and an obsolete request in the same brief cannot silently become a successful selection. Distinguish resolved inputs, observable delivery and host enforcement. Hashes alone establish no delivery.
- **REQ-005** — A combining reader following the discovery contract exposes all qualified collisions and the selected candidate in project, user, bundled precedence. A malformed higher-priority entry blocks unqualified selection. Keep the source and local variation distinguishable when a participant inspects or revisits a selection.
- **AC-005** — A reader can see both origins of a valid collision and choose by qualified identity. Corrupting the higher entry never silently selects the lower one. Without an identified combining reader or independent fixture exercising that exchange, combined behaviour remains unverified (I5). The recipient can identify a local variation alongside a bundled namesake after reopening the work. Unobservable delivery remains unconfirmed.
- **REQ-006** — Give each operation's invocation, prerequisites, inputs, outputs, effects, failures, limits and corrective steps. Keep ordinary local use independent and credentials and private material out of guides, fixtures and public results.
- **AC-006** — An independent reader can run the documented commands on an extracted tree with declared dependencies alone and reproduce the stated outputs, writes and failures. Missing resources or prerequisites lead to an actionable next step. Direct inspection claims neither normalized policy nor verification of unexamined sources.
- **REQ-007** — Before changing navigation, try the proposed representation through generation, resolution and affected readers. Apply LIB-10 whenever a named consumer's interface or its inputs change, even without a release claim.
- **AC-007** — Each affected use identifies the exact candidate and consumer revision, the maintained reader or fixtures exercised and the result or evidence gap. Apply [DEL-05-01/REQ-002](../../PKG-05/DEL-05-01/ScopeOfWork.md) to report the v5.0.0 method break without requiring backward support for that change alone. For all other changes, including later releases, hold unresolved or broken compatibility until a supported path or coordinated adapter exists. No single-root trial or general discovery fixture can establish a consumer result.

- **REQ-008** — Compare skill content, resources, dependencies and effective restrictions using the IF-10 package decision and IF-12 resolution for each available skill. Expose the basis, coverage and limits to the adopting practitioner. An unsupported input cannot establish agreement or justify inferring a policy. Leave sources, permissions and adoption records unchanged.
- **AC-008** — A caller can distinguish a deliberate local difference from an upstream change where history supports it. Without the predecessor, compare the remaining two sources without attributing historical change. Distinguish missing or ambiguous mappings, absent policy evidence, failed or partial comparisons, zero comparisons and complete agreement. Changing only a resource or an effective restriction is visible.

## Production and Verification Method — Praxeology

Try the representation on copies before DEL-01-01 changes production
navigation. Integrate the package contract, authoring rules, readers and
inputs together. Regenerate from the assembled sources once per candidate
and recheck the combined selection. Use prior editions as evidence of
what changed. Only the skill contract governs selection in v5.0.0.

- **VER-001** — Executable check of `validate_agent_instructions.py`, `validate_skill_metadata.py`, generation and direct resolution with and without the index. Vary registry and role text, authority, duplicate keys, descriptions, missing companions, role omission, empty, duplicate, malformed and explicit role lists, commands and escaping links. Remove `execution.json` separately from `project-setup` and a skill whose 4.1.0 control relied on defaults. Require refusal for both. Alter one command limit or remove provenance in separate copies. Replace a package and its own integrity evidence together. Check against independent expected inputs even after regeneration. Compare an intact control with copies adding an `allowed-tools` pre-approval for the restricted command or a different tool, and a nested `metadata.upstream` object. Require refusal at each applicable check while the control retains its restrictions.
- **VER-002** — Comparison with a named reference, [LIB-07](../../../docs/PRD.md#lib-07--support-work-from-intent-through-change) and LIB-08, with an executable check of generation and resolution. Compare the 21 identities, navigation, resources and integrity evidence with the extracted packages in both directions. Account for the authoring method as `create-skill`. Try stale and missing indexes, duplicate and missing packages, a changed support file and a missing Library header. Resolve each name with and without an index. Exercise the retired names and three preserved exclusions against the earlier reduction's inventory. Check package, companion and generated paths for overlap with identified loader roots, including a link into a watched directory. Refuse overlap before writing. For live effects require DEL-03-06 observations under Q6 on that build and layout. Without them leave host behaviour unverified.
- **VER-003** — Executable check on standalone project and user catalogs, then alongside the bundled selection. Add two skills in turn. Validate, rebuild, resolve and inspect each origin, resource and policy. Try a draft before and after permission, reopen a retained variation, then decline another and compare paths and bytes. Check that an earlier layout alone does not supply a package.
- **VER-004** — Executable check of resolver JSON, exits and effects against independently prepared briefs, input hashes and role, method, host and brief restrictions. Try ordered and repeated selections, foreign origins, missing files, path escapes, binding conflicts, absent write authority and a denied command. For `scope-of-work` omit the `{scope_path}` binding and separately remove a required shared tool. Check refusal, explanation and successful use with both present. Confirm policy intersection, explicit denial and no command effects or agent launch. In a clean extraction with an eligible role try bare and qualified `Skill: scope-change` and `Skill: project-setup-retained`. Require the former to identify the skill and the latter to fail as unknown. Resolve `create-skill` and `create-workflow` separately by both forms to their own instructions. Reject old `Workflow` fields, `--workflow` and identities of kind `workflow`, including mixed briefs. Test enabled-host effects separately under Q6.
- **VER-005** — Executable check through an identified multi-origin reader or independent fixture. Collide names across project, user and bundled roots, inspect exposed identities, vary the winning root and break the higher-priority package. Check qualified choices and blocked unqualified fallback at the caller. Repeat after changing only a resource in a namesake and after reopening. Inspect the selected bytes separately from any claim of delivery.
- **VER-006** — Judgment by an independent reader following each command in the [resolver guide](../../../tools/skill_runtime/README.md), including the denial case, in a clean export without Git, siblings, credentials or network. Compare effects and exits, remove prerequisites in turn and follow the corrective steps. Check credential patterns on public inputs and report coverage gaps. Include the comparison command, a two-source comparison, partial coverage and refusal without writes.
- **VER-007** — Judgment by the integration owner comparing changed material and actual callers with DEL-05-01's change-specific reader evidence. Inspect the trial before navigation changes and the assembled result afterwards, including IF-30 inputs and outputs where consumed. Exercise the v5.0.0 method break and check the reported consequence for each caller. Apply the standing protection to a proposed later release and confirm the hold or demonstrated alternative. Keep a pin refusal separate from evidence about the proposed format.

- **VER-008** — Comparison with a named reference, the baseline skill, local adaptation and proposed skill supplied under LIB-15. Exercise `compare_skills.py` with independent integrity evidence for two bundled sources whose integrity references differ. Exchange their bindings and require failure. Try independently known differences in text, resources, command targets and role eligibility. Vary the effective policy with identical entry files. Remove the predecessor, omit both provenance and a restriction, introduce an ambiguous match and compare empty, failed, partial and equal selections. Inspect identities, coverage, reported differences, limits, exits and before-and-after bytes, including the adoption record. Have the recipient identify what remains unknowable.

## Governing Values and Decisions — Axiology

Prefer fewer independent interpretations of eligibility and fewer steps
to identify a source. Keep origins, restrictions, rejections and limits
of the evidence visible.

## Output and Evaluation Matrix

| Output | Objective refs | Requirement/claim refs | Acceptance refs | Verification refs | Evidence expectation |
|---|---|---|---|---|---|
| OUT-001 | SOW-0051, SOW-0065, OBJ-001, OBJ-002, OBJ-007 | REQ-001 | AC-001 | VER-001 | Role and command limits by input, rejected pre-approval and detected loss of restrictions. |
| OUT-001 | SOW-0051, SOW-0065, SOW-0066, SOW-0075, OBJ-001, OBJ-002, OBJ-005, OBJ-008 | REQ-002 | AC-002 | VER-002 | Inventory, navigation, integrity, resources, direct selection and exclusions. Placement checked separately from observed host effects. |
| OUT-001 | SOW-0068, SOW-0074, OBJ-002, OBJ-005, OBJ-007 | REQ-003 | AC-003 | VER-003 | Local skills exercised under their own origins, private and registered choices distinguished and unsupported forms excluded. |
| OUT-002 | SOW-0003, SOW-0041, SOW-0051, OBJ-001, OBJ-002, OBJ-007 | REQ-004 | AC-004 | VER-004 | Source digests, effective restrictions, failures and observed non-execution. |
| OUT-003 | SOW-0003, SOW-0041, SOW-0065, OBJ-001, OBJ-005, OBJ-007 | REQ-005 | AC-005 | VER-005 | Combining reader identity, candidates visible to the caller and choice or refusal. |
| OUT-004 | SOW-0009, SOW-0024, SOW-0041, OBJ-001, OBJ-002, OBJ-005, OBJ-007 | REQ-006 | AC-006 | VER-006 | Guide compared with actual operation, omissions and corrective steps. |
| OUT-004 | SOW-0065, SOW-0066, SOW-0068, SOW-0075, OBJ-002, OBJ-005 | REQ-007 | AC-007 | VER-007 | Exact reader results, breaks, evidence gaps and applicable dispositions. |
| OUT-005 | SOW-0082, OBJ-003, OBJ-005, OBJ-007 | REQ-008 | AC-008 | VER-008 | Known two- and three-source differences, uncertain attribution, no false match and unchanged sources. |
| OUT-005 | OBJ-007 | REQ-006 | AC-006 | VER-006 | Independent comparison command use, failure and correction in a clean extraction. |
| OUT-005 | OBJ-005 | REQ-007 | AC-007 | VER-007 | Affected consumer comparison, break or gap for the operation. |
