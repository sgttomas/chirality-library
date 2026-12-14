---
name: decomposition-method
description: Take an undertaking from its purpose through three decisions to an independently audited division of work.
metadata:
  kind: instruction
  surface: reference
---
<!-- Library maintenance only. The source is workflows/software-decomp/resources/method.md.
     Refresh the ordinary copy in project-decomp in the same change and verify with
     cmp workflows/software-decomp/resources/method.md workflows/project-decomp/resources/method.md
     so either package can be used on its own. -->

<a id="project-decomp--method"></a>
<a id="software-decomp--method"></a>

# Dividing an undertaking

## Method

### Operational — "How to do?"

Start with the change someone wants to see. What will they be able to do,
what would show an improvement, and who can judge it? Work back from that
use to the contributions, inputs and examinations it needs. Keep proposals
within the stated purpose and make gaps explicit. Never invent work,
sources or decisions to fill them.

Use the [contract in this package](contract.md) at each group. It supplies
the particular sources, boundaries and examinations for the selected work.
WORKING_ITEMS coordinates the proposal, integrates bounded contributions
from TASK and brings the checked proposal to the human who can decide.
Keep the project's authority, professional judgments and technical holds
with those who have them.

### Output Target

Keep a concise main document and its companion registers together under
`DECOMP_ROOT` (normally `<EXECUTION_ROOT>/_Decomposition/`). Identify the
working document, authoritative registers and any derived renderings.
Record significant choices and their grounds where they govern the work.
Keep unresolved issues with their IDs, consequences and who can resolve
them. Revise the working package after feedback and check
[validity](contract.md#validity) against the actual candidate.

For new work use a Git branch and pull request. In its description quote
the owner's words for each accepted group and name the exact reviewed
commit SHA. Build the next proposal on that accepted commit, except in a
[combined review](#combined-review-for-a-small-reversible-undertaking).
A review approval or a merge alone cannot supply the decision. Create no
decomposition snapshot folders or latest pointers. Ordinary files suffice
to read the method or develop a proposal. If Git, review or integration
is unavailable, return what can be examined, the missing step and the
last accepted basis.

### Combined review for a small, reversible undertaking

The human may choose to decide all three groups in one sitting for small,
reversible work. Otherwise take the decisions separately.

- Prepare group 2 on the proposed group 1 state and group 3 on the proposed
  group 2 state. Complete the independent audit before the sitting.
- Present all three groups against the same audited pull request head.
  Record which groups the owner's words cover at that SHA.
- A material change during the sitting reopens the affected group and
  every later group. Refresh dependent preparation and audit on a new
  commit before deciding them. Only earlier unaffected decisions can stand.

### Preparation and checkpoint groups

#### Group 1 preparation — basis, normalized scope, vocabulary, objectives

Establish the [sources and decisions](contract.md#group-1-sources) before
normalizing scope. Identify the source (path and revision or hash for a
document), the acceptance decision and its authority, the portions covered,
intended use and shared constraints. Distinguish that basis from proposals,
supporting observations, assumptions and unanswered questions. Keep
restricted evidence with its holder and say what cannot be verified.

Turn the scope into a structured scope of work (SSOW). Give each atomic
Scope Item a stable ID, statement, `SourceRef` and status. Propose `IN` only
within the authorized basis, use `OUT` for explicit exclusions and `TBD`
for unsettled portions. Preserve the decision boundary when an item needs
splitting. Supporting observations alone generate no Scope Items. Package
assignment comes in group 2.

Build the Vocabulary Map. Derive a small set of testable Objectives from
the intended improvement and map them to Scope Items as far as the basis
supports. Gather the signals for dividing the work, including what the
sources leave open. Check identity, provenance, classification and internal
consistency. Bring gaps, conflicts and proposed interpretations together.

**Checkpoint group 1.** The human confirms or corrects the basis, normalized
scope, vocabulary, objectives and signals for the structural proposal.

<a id="group-2-preparation--packages-deliverables-product-structure-coverage-exceptions"></a>

#### Group 2 preparation — Packages, Deliverables, coverage, exceptions

Propose flat Packages around cohesive responsibilities. Give **every**
Scope Item, including `OUT` and `TBD`, exactly one accountable Package.
Only `IN` items map to Deliverables. Keep the other items' sources and
homes visible. Where responsibilities overlap, propose an evidenced split
or take the boundary to the human.

Within each Package define bounded Deliverables. Give each a stable ID
coupled to its Package, description, responsible party, type, anticipated
artifacts, scope and objective links. Use the selected
[entities and tables](contract.md#artifacts-and-schemas). Mark unsupported
details `TBD` and list the gap. Preserve IDs across revisions unless the
owner expressly requests renumbering.

**What would show that it works?** For each Deliverable state the expected
examination and what it would observe. Identify what is inexpensive enough
to repeat during the work. Name the check for each Objective and the
Deliverable or integration owner that carries it. Checks can be shared.
List missing checks, unknown carriers and costly examinations for decision.
The human can accept a cost, split off an examinable part or consider work
to establish a means of examination.

Where the contributions combine, name the thinnest path through the result
that exercises the intended use and who will try it. Distinguish what a
component check could establish from what only that path could show. Where
an unsettled shared interface makes separate examination impossible, propose
a coupled core. Name its members, one integration owner, the shared check and
why it is needed. Keep members' IDs, Packages and contracts. A settled input
or a late prerequisite alone does not make a core.

**Can the examination be made when promised?** Identify the inputs to each
contribution, shared check and first demonstration. For each use name the
consuming Deliverable or integration owner, the condition the input must
meet, when it matters and the source location or unresolved source. An
input may support one use while another must wait. Compare the evidence
with the proposed order. Ask what later change could invalidate an earlier
result and who would repeat which comparison. Revise the order, split the
work or expose the conflict. An integrated path gives no order of work
by itself.

Apply the [specialist examinations](contract.md#group-2-examinations).
Check coverage both ways. Follow each accepted item to its contribution,
inputs and examination, then each proposed contribution back to its
authority. Check IDs, homes, responsibilities, interfaces, artifact types
and objective links. Prepare Coverage & Telemetry and exceptions. Identify
what the checks read, omitted or could not compare. Repair and recheck the
affected proposal.

**Checkpoint group 2.** Present the division, examinations, coverage and
findings together. Include what would change when the human can first see
a working result. The human confirms or revises the structure and decides
how to treat exceptions, including any proposed coupled core.

#### Group 3 preparation — independent audit and final package

Incorporate the first two decisions. Recheck the main document and
companions, including the SSOW, Scope Ledger, Vocabulary Map, Objectives,
Packages, Deliverables, Artifacts, examinations, coverage, unresolved
issues, decision history and companion inventory.

Have a separate reviewer who did not author the candidate audit the exact
commit against the sources and group decisions. Trace scope and contributions
in both directions, check exclusions and unknowns, and apply the
[specialist audit](contract.md#group-3-audit). Compare the proposed handoff
with what its recipient can read. Repair defects and have affected work
rechecked. Show the human outstanding findings and limits. Without the
independent audit the candidate remains pending.

**Checkpoint group 3.** The human accepts the audited decomposition for
downstream use or returns the affected parts for repair. Rendering the
accepted work adds no checkpoint. This decision accepts a division of work.
It establishes no result of the planned examinations.

### Integration and handoff

Before merging, check that the decomposition files will be byte-identical
to the audited commit. If the integration branch (normally `main`) changed
any decomposition file concurrently, even on a clean merge, update on a
new commit and repeat the affected audit and decisions. Unrelated changes
alone need no repeat. If integration is held, report acceptance at the
audited SHA with integration pending.

After the authorized merge, verify the actual merged files against the
audited ones. Resolve any difference before handoff. Give `project-setup`
the merge SHA and pull request, accepted portions and constraints, IDs,
examinations and carriers, open conditions and the
[inputs each consumer needs](contract.md#dependency-handoff-to-setup).
Keep each use, condition, trigger and source distinct, including reciprocal
needs, unknown sources and technical holds. A need commits no supplier
and sets no automatic order. After scope exists, setup uses
`dependency-extract` to author actual needs in each consumer's
`deliverable.yaml`. A general interface alone implies no such pairs.
Derive reverse links and views on demand. Keep no parallel dependency
register.

### Recovery

After interruption inspect the actual branch, review and integration
state before retrying an operation. Compare the working files with the last
decided commit and identify work still usable, checks still due and who
can resume. Preserve the last integrated basis. A changed source reopens
the decisions it affects and their dependent checks. Preserve unaffected
IDs, mappings and decisions. Use successor commits and, after integration,
a new pull request. Acceptance never transfers to changed bytes.

**Earlier snapshot runs.** Keep the adopted edition and its evidence.
For the preceding project procedure read `workflows/project-decomp/` in
the published `library-v3.11.0` files of `sgttomas/chirality-library`.
For a software run that used snapshots, recover its selected edition
(`library-v3.6.1` includes that procedure under `workflows/software-decomp/`).
Use the complete package from that edition, including its contract and
method. With the tag available locally, for example, read the earlier
project procedure with
`git show library-v3.11.0:workflows/project-decomp/resources/method.md`.

Resolve the run's applicable `_LATEST_GROUP1.md`, `_LATEST_GROUP2.md` or
`_LATEST_ACCEPTED.md` to the immutable `checkpoint_snapshots/<group>-<UTC>/`.
Check `DECISION.md`, paths, roles and hashes in `ACCEPTED_MANIFEST.csv`,
and `HANDOFF_STATE.md` for the upstream basis, derivatives, closure,
reruns and blockers. Follow the accepted chain. A broken pointer or hash
leaves the affected basis unverified. Recover the identified content
before relying on it. Leave the originals intact. Only an authorized
in-flight run may continue under its adopted procedure, with a fresh
snapshot for each decision and a pointer update only after completion.
Reading an earlier run authorizes neither resumption nor conversion.
