---
name: scope-change-current-project
description: Bind the three amendment decisions, permitted edits and downstream work.
metadata:
  kind: instruction
  surface: reference
---
# Current PROJECT/SOFTWARE scope amendment

Use this method where the project has adopted `ScopeOfWork.md` and
consumer-local `deliverable.yaml`. Start from a human request or an
evidence-backed proposal. WORKING_ITEMS retains integration ownership
through independent examination and return. The human owns the three
decisions below. Resolve any conflict with the project's authority before
the affected action. Continue independent work.

## Basis and permitted changes

Identify the requested change, project root, accepted PRD/decomposition and
relevant companions, actual working carriers, affected localities, and exact
allowed writes. An immutable accepted snapshot is evidence, never the amendment
target. Where the only decomposition carrier is a snapshot, prepare a successor
working candidate and name its eventual pointer change in the propagation plan.
Keep the preceding basis recoverable. Preserve stable IDs and reserve retired IDs;
renumbering needs an explicit owner decision.

Separate changed purpose/commitments, decomposition allocation and downstream
implementation. A PRD revision keeps its actual approval route. This amendment
can carry exact PRD or ScopeOfWork edits only when the accepted propagation plan
names those carriers and their authorized decisions; otherwise return them to
the owning assignment. Approval of a PRD alone does not amend decomposition.
Ordinary factual reconciliation under unchanged commitments uses
`bounded-reconciliation`, not this formal amendment route.

Use the project's existing review/change record for the amendment. It must bind
an amendment identity, each grouped decision to its exact reviewed revision or
content, actions by entity/ID, impact, exact edits, allowed writes, propagation
owners, checks and remaining obligations. A committed reviewable document can
carry these together; separate registers or checkpoint directories are not
required unless the project adopted them. Preserve the decision-bearing basis
for each group before the next group relies on it. An action cannot gain authority
from a mutable proposal or an unaccepted poststate. Source history preserves
prior records; do not overwrite historical acceptance evidence.

## Group 1 — change and impact

Prepare the requested change and evidence-backed impact before asking for the
first decision. Identify the relevant objectives, PRD clauses, packages,
deliverables, criteria, inputs/consumers and derived publications. Distinguish
actual effects from assumptions and unknowns. Name which sources are governing
working carriers, accepted historical evidence or derivatives.

Break the proposal into actions. Check ADD identities and parents. Use MODIFY
for changed attributes or mappings and RECLASSIFY for changed parentage,
identifying whether scope changes. For REMOVE, MERGE, SPLIT or RECLASSIFY,
account for every affected child, successor and scope mapping. Preserve the originating
partition, coverage and identity invariants. If a proposal changes the meaning
of those invariants, surface it as a contract-level change. Determine actual
consumer consequences by following each use, including affected interfaces,
checks and derivatives outside the proposed edits. Inspect the conditions on
each use and preserve technical holds. The human accepts or returns the change
and impact before any governing source changes.

## Group 2 — exact amendment and propagation

Prepare the exact amendment against the accepted predecessor and group-1 decision.
Name each action, affected entity, changed commitment/reference, file and exact
write boundary. Identify any changed requirement in the PRD and its actual owner
approval. List propagation work, its owner, required examination and disposition:
apply in the candidate, carry after acceptance, or explicitly leave outside scope
with the consequence stated. Do not represent a deferred obligation as fulfilled.

Where a source fact is intentionally superseded, identify its source location,
old meaning/value and accepted replacement in the amendment. An extension that
does not contradict the prior fact remains distinguishable. There is no need for
a parallel supersession register unless a selected consumer requires it.

For existing contracts, distinguish exact edits in the candidate from
deferred revisions. For each deferred MODIFY or scope-changing RECLASSIFY,
specify the exact contract parts to revise. Bind the prior valid contract
and hash when assigning `scope-of-work MODE=REVISE` after group 3 acceptance.
Defer new localities to `project-setup` after acceptance. Retire an entity
in the governing decomposition with its amendment reference and retained
source. Preserve its files and decide each remaining consumer condition
on its own evidence.

The human accepts or returns the exact amendment and propagation plan. Record
the exact reviewed basis and allowed edits. Internal checks and repairs within
that basis add no approval prompts.

## Group 3 — independently examined poststate

Apply only the group-2 edits to the reviewable candidate. Keep accepted discovery
pointers on their preceding basis until this poststate is accepted. Re-derive
changed generated artifacts from maintained sources. Produce an action-by-action
comparison with the predecessor, applicable checks and unresolved obligations.

A separate reviewer who did not author/apply the amendment examines the entire
affected poststate against groups 1 and 2, source meanings, scope coverage,
identity/parent integrity, write boundaries and propagation dispositions. A
missing new locality deliberately deferred to setup is a pending setup obligation,
not an implementation success or an unexpected amendment defect. Keep both the
raw finding and its accepted disposition visible. New findings get their own
assessment; do not label them expected simply to obtain a pass.

Use actual current capabilities for the claims they support:

- Compare the affected decomposition and PRD sections and mappings directly
  against the accepted amendment and predecessor. Bind sections by meaning
  and heading in the originating decomposition. Report ambiguous bindings.
  Where applicable use the [register and structure checks](../../../tools/validation/README.md)
  and identify any parts they did not examine.
- For existing authored localities, run
  `zsh tools/validation/check_min_viable_fileset.sh --current <DEL-path> <DEL-ID>`
  and `python3 -B tools/scope_of_work/validate_scope_of_work.py <ScopeOfWork-path> --json`
  where relevant. The first needs zsh/Python/PyYAML; the second checks contract
  format, not substantive adequacy.
- Use the [declaration checks and bounded queries](../../dependency-extract/resources/tools.md)
  within their read boundary. Inspect actual affected inputs and uses
  separately. If a tool is unavailable, read the permitted sources directly
  and state the coverage limit and the unperformed check.

Present the audited candidate, checks, remaining obligations and exact
acceptance-conditional edits: pointer changes, accepted-basis references and
any other changes that require group-3 acceptance. The human accepts or returns
that poststate. Apply only those listed conditional edits after acceptance and
check that the actual result matches the accepted candidate. Preserve the
reviewed evidence and identify the applied revision. A new substantive change
returns to the affected decision; unaffected decisions remain valid.

## Product structure

Where the decomposition states a product structure, bind its Product
Structure and Interface Register sections by heading text, and its Allocation
section where it has one (a product of one Module has none), and treat
`MOD-NN` and `IF-NN` as stable identifiers like the others. Moving a Module to another steward Package
is an amendment under this route. Adding or splitting a Module, correcting its
code locations, and adding these sections to a decomposition accepted without
them are the project's ordinary corrections and need no amendment. Where an
accepted amendment changes the structure, name the project's maintained
structure file, `{EXECUTION_ROOT}/PRODUCT_STRUCTURE.md` unless the project
keeps it elsewhere, in the propagation plan and its allowed writes, so that
the decomposition and the maintained file do not diverge.

## Propagate and return

Route the accepted actions and write limits to
[incremental setup](../../project-setup/resources/current-project.md#accepted-scope-amendments).
Each receiving owner checks the actual work against that decision. Carry
unexamined actions as open, including changes to consumers and derivatives.

Have a TASK that neither authored nor applied the amendment
[examine closure](../../audit-scope-closure/SKILL.md). Return amendment acceptance,
implementation/propagation completion and open conditions separately. Neither a
passing structure check nor amendment acceptance establishes product acceptance,
release or consumer adoption. The project retains its actual owners and holds.

On interruption, recover the last accepted decision basis, candidate state,
actual applied operations and remaining actions from the owning work/review.
Do not replay a write merely because its confirmation is missing. Preserve useful
partial work and request only a genuinely missing reserved decision.
