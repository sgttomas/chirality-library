---
schema: chirality-deliverable-sow/v1
deliverable_id: DEL-03-06
package_id: PKG-03
decomposition_basis: execution/_Decomposition/PROJECT_DECOMP.md
project_scope_refs: [SOW-0083]
package_objective_refs: [OBJ-002, OBJ-004, OBJ-005]
---

# Optional amendment workflow

## Purpose and Objective Traceability

An examiner returns after a wait. A source at the same path has changed.
Can they tell which obligations still apply, what a previous step saw and
what must be read again before anyone acts?

The workflow software maintainer supplies one optional definition
under [SOW-0083](../../_Decomposition/ScopeLedger.csv). It supports recovery
(OBJ-002), coordination from current evidence (OBJ-004) and a project's
choice of whether to run it (OBJ-005). Apply [LIB-16 and LIB-17](../../../docs/PRD.md#lib-16--choose-executable-coordination)
and the [examination in use](../../_Decomposition/PROJECT_DECOMP.md#first-use-of-a-skill-across-a-change).
The definition and authorized host trials are separate from the v5.0.0
skill offering. That edition includes no executable T3 Code workflow.

## Deliverable Definition — Ontology

- **OUT-001** — One inspectable, versioned T3 Code definition for following an accepted amendment, with its required inputs and resources. MOD-23 supplies IF-31 under the [software map](../../PRODUCT_STRUCTURE.md#interface-register).
- **OUT-002** — Guidance on inspecting, enabling, interrupting and recovering a run, with controlled cases for exercising the definition against an identified host.
- **CLM-001** — DEL-06-03 owns the inquiry and comparison of routes. DEL-03-03 supplies method identity and resolution. DEL-03-04 owns verification routing and disclosure checks. DEL-05-01 examines distribution and affected consumers. The host owner controls evaluation, access, enforcement, triggers and storage. The project appoints examiners, makes decisions and owns implementation, repair and closure.

A definition can be read without evaluating it. A run uses a particular
version. A recorded step result is evidence of an earlier observation.
The project sources and the decisions binding them govern the inquiry.
A completed run may return unexamined work.

## Completion and Reliance Basis — Epistemology

- **REQ-001** — Permit inspection and refusal before any loader can evaluate the definition. Identify the definition, required host and build, loader roots, dependencies, actors, permissions, triggers, data, destinations and possible effects. Respect CLM-001 and Q6.
- **AC-001** — Receiving or inspecting the material, saving or exposing a skill, selecting it or attempting an unsupported selection under V8 cause no evaluation, installation, registration, trigger enablement or run. Before evaluation the reader can account for everything in REQ-001 against the actual sources and decline activation. A disconnected server never transfers work to a different server.
- **REQ-002** — Start from the predecessor and the exact accepted decisions, actions, limits and affected uses. Route only authorized examination requests. Leave the project read-only. Require an examiner independent of authorship and application for closure.
- **AC-002** — The examiner can challenge the supplied list, follow an unchanged caller and return evidence and gaps per action. Missing or conflicting authority, unavailable access, lack of independence and unverified consequences each prevent a claim of full closure. Neither the definition nor its delegates write to the examined project, approve work or repair it. Even when every requested return is complete, the project alone decides closure.
- **REQ-003** — Preserve the run's version, input identities, permitted references, outstanding requests and holds. On return, recheck authority and the current source for any decision that depends on it. Account for supersession and unfinished earlier versions.
- **AC-003** — After interruption, the recipient can separate a replayed observation from a fresh reading, identify changed or superseded inputs and trace an open action to its owner. A missing compatible resource stops the affected use. No later definition silently takes over.
- **REQ-004** — Distinguish waiting, refusal, cancellation, failure and completion. Limit each disclosure and retained result to permitted recipients and storage. Determine the outcome of an uncertain effect or establish protection against duplication before retrying.
- **AC-004** — A missing reply stays visible. Refusal does not trigger automatic retry. Cancellation accounts for work already sent. An uncertain operation without demonstrated duplicate protection remains unresolved. No raw resolver context, private source, sensitive path or step result crosses an unauthorized boundary.
- **REQ-005** — Give the adopter the conditions, limitations and recovery route for each supported configuration. Confirm the check route with DEL-03-04 before relying on execution evidence and screen public material before sharing it. Keep inspection evidence separate from runtime, compatibility and benefit claims.
- **AC-005** — A recipient can identify the definition and resources, decline activation, use the inquiry without Workflows and determine what was exercised on which build. Unsupported cases and unsuccessful or unavailable comparisons remain explicit. An affected reader retains a supported path or the incompatible change stays held. Required checks, omissions and actual executions are distinguishable. Public artifacts have disclosure clearance covering both scanned and unscanned material.

- **AC-006** — Before authorizing evaluation, a reader can trace a fixed inquiry through the identified definition and its dependencies, identify possible effects, missing evidence and what remains for a person to decide. The reader can distinguish inspection from checks that would exercise TypeScript and the actual host.

## Production and Verification Method — Praxeology

Start with a fixed case from [the amendment method](../../../skills/scope-change/SKILL.md)
and [its closure inquiry](../../../skills/audit-scope-closure/SKILL.md).
Trace it on paper outside discovery and watched directories. For
execution use a separately permitted test host with its actual injected
globals, approved triggers and controlled substitutes for external actions.
Identify the running build independently of the source tag. Keep the
definition's distribution location open until the Q6 conditions can be met.

- **VER-001** — Executable check on the authorized host after the separate inspection in VER-006. Identify the running build, loader roots and resolved package layout. With Workflows enabled, observe loader activity, installations, registered definitions, enabled triggers and run starts before and after receipt, inspection, refusal, skill saving and discovery. With an eligible role try bare and source-qualified `Skill: scope-change` and `Skill: project-setup-retained`. Confirm the intended skill for the former and unknown for the latter. Distinguish the valid skills `create-skill` and `create-workflow` by both forms. Reject earlier selection syntax and identities of kind `workflow` without substitution or execution. Use a harmless positive control for detecting starts. Disconnect the selected server with another permitted test server reachable and monitored. Confirm that no work moves to it. An unobservable effect stays unverified.
- **VER-002** — Comparison with a named reference, the actual amendment decisions and source revisions. Omit a required initial decision, supply an unaccepted proposal in its place and try conflicting decisions in separate cases. Verify that the affected action stays unresolved and no unauthorized request is sent. Include a missing use outside the diff, a denied read, the author and an applier as proposed examiners. Inspect grants, attempted operations, returns and the project before and after, including delegated effects. An independent examiner checks that every unresolved action remains visible. Repeat with complete, consistent evidence for every action. Check that the result reports the evidence for a decision and leaves the actual closure decision and project records with the authorized owner.
- **VER-003** — Executable check on a permitted V9 run. Pause for a contribution, change the content at the same path, supply a later definition and resume. Compare the observed step identities, fresh reads, outstanding holds and receiving result. Repeat with a superseding decision, missing dependency and withdrawn authority.
- **VER-004** — Executable check using distinguishable harmless markers and an observable substitute receiver. Interrupt after an effect but before confirmation. Exercise guarded and unguarded retries, refusal, silence, failure and cancellation. Count accepted effects and outstanding deliveries at the receiver. Examine actual stored, transmitted and returned data against the permitted boundaries, including failure paths.
- **VER-005** — Judgment by an independent adopter comparing the guidance with observed behaviour on the stated build, including the disabled route. Compare the tests selected by DEL-03-04 with those required in VER-006 and the ones actually run. Run `validate_run_record_leaks.py` over the proposed public change. Compare its coverage with the intended files and have the custodian inspect content beyond the scan patterns, including an innocuous marker standing for material withheld from release. Exclude uncleared material. For a change affecting a named consumer, independently exercise its maintained reader or fixtures on the exact candidate under DEL-05-01/REQ-002. Record limits and any hold or supported adapter in the existing review.

- **VER-006** — Comparison with a named reference, the fixed amendment case and the IF-31 and IF-32 boundaries. Without loading code, compare the inspection guidance item by item with REQ-001, the definition, dependencies and identified host configuration. Omit a trigger, dependency and data destination from the guidance in turn. Detect each discrepancy before evaluation. Trace a request, an absent input and a return after interruption. Identify the authority and effects of each step and what inspection cannot establish. Compare the required examinations with the actual test selection for the proposed location, including a Python-only selection. Name omitted checks and leave TypeScript and host behaviour unverified until separately exercised.

## Governing Values and Decisions — Axiology

- **AX-001** — Reduce the work of recovering an inquiry without losing a hold, widening access or transferring a person's decision to the program.

## Output and Evaluation Matrix

| Output | Objective refs | Requirement/claim refs | Acceptance refs | Verification refs | Evidence expectation |
|---|---|---|---|---|---|
| OUT-001 | OBJ-005 | REQ-001, CLM-001 | AC-001 | VER-006, VER-001 | Disclosures checked against source before evaluation. Separate observations of non-activation and no transfer after disconnection. |
| OUT-001 | OBJ-004 | REQ-002, CLM-001 | AC-002 | VER-002 | Decisions, operations and independent findings per action, including the omitted use. |
| OUT-001 | OBJ-002, OBJ-004 | REQ-003 | AC-003 | VER-003 | Earlier observations distinguished from current evidence and held work. |
| OUT-001 | OBJ-002, OBJ-005 | REQ-004 | AC-004 | VER-004 | Receiver, retention and retry evidence with uncertainty exposed. |
| OUT-002 | OBJ-002, OBJ-005 | REQ-005, CLM-001 | AC-005 | VER-006, VER-005 | Check selection, public clearance, actual build, recovery, inactive use, limits and affected-reader results. |
| OUT-002 | OBJ-002, OBJ-005 | REQ-001, REQ-005, CLM-001 | AC-006 | VER-006 | A trace before evaluation, its authority limits and the gaps in executable coverage. |
