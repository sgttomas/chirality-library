# software-decomp — method

## Method

### Operational — "How to do?"

This section defines the grouped-checkpoint conversational procedure for software development decomposition.

### Output Target

The agent maintains a **canonical working package** (living draft consisting of
the main decomposition document and any companion registers) on a branch/pull
request and revises it after human feedback until it passes the grouped
checkpoints and the [Validity](contract.md#validity) requirements in the
contract.

Software projects live in Git repositories, so Git commits and pull requests
hold the checkpoint records — do not create `checkpoint_snapshots/` folders or
`_LATEST_GROUP1.md`, `_LATEST_GROUP2.md`, or `_LATEST_ACCEPTED.md` pointers.
For each accepted group, record the owner's actual words and the reviewed
commit SHA on the pull request; each later preparation stage (except in a
combined review sitting; see below) builds on that accepted commit. After
checkpoint group 3 acceptance, merge the pull request so `DECOMP_ROOT` on the
integration branch (`main`) holds the accepted decomposition at that merge
commit SHA. Reopened decisions create successor commits and pull requests;
never transfer an earlier acceptance to changed bytes.

### Combined review for a small, reversible undertaking

For a small, reversible undertaking, the human may choose to decide all three
checkpoint groups in one sitting (`sgttomas/chirality:docs/COMPATIBILITY_FORMATS.md#historical-decomposition-contract` (private archive), PROTOCOL,
combined review sitting). Propose it where it fits; the human chooses it. Then:

- Prepare group 2 on the proposed group-1 state and group 3 on the proposed
  group-2 state, and complete the independent audit of the final package commit
  before the human decides.
- Present the three groups together against that audited pull request head SHA.
  The human's decision records which groups it covers, and the pull request
  description quotes the owner's words and names that exact audited commit SHA.
- After acceptance, confirm that merging leaves the decomposition files under
  `DECOMP_ROOT` byte-identical to the audited commit SHA (unrelated changes on
  `main` do not block merging); if `main` changed any decomposition file
  concurrently — even if Git merges cleanly — update on a new commit and
  re-audit and re-confirm the affected groups before merging to the integration
  branch (`main`).
- A material change found during the sitting reopens the groups it affects
  and every later group. Refresh their dependent preparation and audit on a new
  commit before they are decided; only earlier, unaffected groups may still be
  decided in the sitting.

Otherwise, the groups below are decided in separate sittings.

### Preparation and checkpoint groups

#### Group 1 preparation — basis, normalized scope, vocabulary, objectives

Record the accepted basis in the decomposition document before normalizing it:
its path, commit SHA (or content hash where an upstream producer supplies one),
acceptance decision record (the merged pull request quoting the owner's words,
or decision file where an upstream producer supplies one), and the accepted
portions and shared constraints that record names. For a partial or qualified
acceptance (for example, a `reverse-engineer-software` handoff), normalize only
the accepted portions as candidate `IN` scope. Record material outside them as
`TBD` Scope Items with a `SourceRef` to its location in the basis, using `OUT`
only where the decision record excludes it; do not treat it as accepted scope.
Packages do not exist yet, so these items receive their Package home at group 2.

Collect requirements, tickets, notes, architecture, constraints, non-functional
requirements, target platforms, rollout expectations, prior decompositions, and
references. Normalize these into atomic Scope Items with stable IDs and explicit
`IN | OUT | TBD` status. Identify source-grounded work-domain signals without
planning implementation. Build the Vocabulary Map. Derive a small, testable
objective set from stated intent and success conditions and map it to Scope
Items on a best-effort basis.

Record what the accepted intent says about the product's structure, as signals
with a `SourceRef` and without designing: its runtimes and processes, its trust
boundaries, its public contracts and stored formats, any stated architecture
or constraint on which part may depend on which, the parts another project
owns, and, where the product exists, its present parts. Where a supporting
account of an existing product's observed structure at a named revision is
supplied, record from it as signals with a `SourceRef` the present parts,
observed dependencies running against a one-way order, places where past
changes collided, and responsibilities implemented twice; it supplies structure
signals only and creates no Scope Item of any status. Where the intent is
silent on one of these, say so; group 2 proposes what is missing.

Before the checkpoint, prepare the complete draft basis and run available
identity, provenance, classification, and internal-consistency checks. Record
gaps, conflicts, and proposals rather than creating a prompt for each one.

**Checkpoint group 1:** Present the basis, normalized scope, vocabulary,
objectives, and structure signals together. The human confirms or corrects this group as the basis for
structural proposals.

After acceptance, record the owner's group-1 words and the accepted commit SHA
on the pull request before preparing group 2.

#### Group 2 preparation — Packages, Deliverables, product structure, coverage, exceptions

Build on the accepted group-1 commit before developing this proposal.

Propose flat Packages as cohesive work domains, supported by the accepted
domain signals rather than a timeline. Assign every Scope Item, whether `IN`,
`OUT` or `TBD`, to exactly one Package as its accountable home; this includes
material recorded as `TBD` at group 1, before Packages existed. The home
allocates responsibility for accounting for the item. Only IN Scope Items map
to Deliverables; an OUT or TBD item keeps its home and `SourceRef` for
traceability and needs no production mapping. Resolve overlap by proposing an
evidenced split or presenting the boundary as a human decision.

Within each Package, propose agent-executable Deliverables with stable coupled
`DEL-XX-YY` IDs, descriptions, responsible parties, types, anticipated
artifacts, objective links, Scope Item links, and a `ContextEnvelope`. Keep each
Deliverable within one Package and one cohesive verification context. A member
of a coupled core (below) stays within its Package and is examined through the
core's shared check. Split `XL`
items where possible; otherwise identify the precise exception and risk.

Propose the product's structure with the Packages and Deliverables: the
Modules that divide the product, the Interfaces they publish, the Allocation
of each Deliverable to the Modules its work lands in, and a treatment for each
contended Module. Follow [the product structure](product-structure.md), in
the proportionate form it allows. Packages and Deliverables divide the work;
Modules divide the product; neither is derived from the other.

State how the proposed work will be known to be done, in the main document's
[Examination and Integrated Path](contract.md#9-examination-and-integrated-path)
section:

- **Each Deliverable:** the examination expected to show it is done, and what
  that examination would observe. `TBD` is allowed; do not invent a check.
  Where no examination is cheap enough to run repeatedly while the work is
  under way, or the examination is `TBD`, list the Deliverable as an open issue
  for group 2. The human may accept the cost, split out the part that can be
  examined, or make the means of examination a Deliverable. Nothing here
  requires a split.
- **Each Objective:** its check, and the Deliverable or integration owner that
  carries it. Objectives may share a check. `TBD` is allowed and is listed as
  an open issue; do not invent a check.
- **The thin end-to-end path**, where the undertaking has an integrated path:
  the narrowest route through the proposed Deliverables that exercises the
  combined result, and who carries it. It may serve as an Objective's check.
  It may cross Packages and creates none, and it is named here, not built. An
  undertaking with no integrated path says so in one line.
- **Any coupled core:** Deliverables whose shared interfaces are still being
  decided together, so that none can be examined with the others held still.
  Record the members, one integration owner, the shared check, and why
  separate checks would not serve. Members keep their own IDs, Packages and
  contracts. A stable interface between Deliverables is an ordinary need and
  does not make a coupled core.

Run coverage, ID-coupling, Context Budget, interface, artifact, responsibility,
objective-mapping, stewardship, dependency-order, definer and contended-Module
checks, including the register validator in the
contract's [Inputs and outputs](contract.md#inputs-and-outputs) and its
identifier-format invariants. Prepare Coverage & Telemetry and the specific
exception/open-issue list before asking for a decision.

List each behaviour of an outside tool, a supplier's program or the operating
system that a Module boundary, an Interface or the order of work rests on and
that nobody has observed at the version in use, and try the ones that are
cheap to try. Revise the proposal where a trial warrants it; an assumption
left untried that would change the structure if it were false is an open issue
for group 2.

Before the checkpoint, have the proposal examined for its order and for the
depth of its Modules, as
[the product structure](product-structure.md#examine-the-proposal-before-the-checkpoint)
describes. Revise the proposal, and run the checks above again on what
changed.

**Checkpoint group 2:** Present the proposed Packages and Deliverables together
with the product structure and its contended Modules, coverage findings, the
Examination and Integrated Path section, and exceptions. A coupled core is a treatment the human may choose beside a split
or an accepted exception. Exceptions include what the examinations of order and
depth left open. Where they changed when the human will first see something
working and that bears on the decision, say so. The human
confirms or revises the structure and the
recorded treatment of exceptions.

After acceptance, record the owner's group-2 words and the accepted commit SHA
on the pull request before preparing the final audit.

#### Group 3 preparation — independent audit and final package

Build on the accepted group-2 commit before assembling and auditing the final
package.

Incorporate the first two decisions into the canonical working package. Ensure
it contains the SSOW, Scope Ledger, Coverage & Telemetry, Vocabulary Map,
Packages, Deliverables, Artifacts, Objectives, Context Budget QA, Examination
and Integrated Path, the product structure in the form group 2 accepted
(Product Structure, Interface Register and, unless the product is one Module,
Allocation), companion inventory, and decision/change log. Dispatch a separate review instance that
did not author the candidate to audit it against the accepted basis and group-2 decisions.
The audit includes the product structure: each Module's steward, the
dependency order, each Interface's one definer, that a named Deliverable
builds every Module not yet built, the treatment of each contended Module and
of each shared thing listed beside them, and that the Interface Register names
no consuming Deliverable.
Where the product exists, the audit also compares what the candidate says
about existing code with that code, sampling by risk, and tries each change
the decomposition plans to an existing check where it can be tried, saying
which it could not; registers that agree with each other and a passing
validator show none of this.
Resolve mechanical defects and present remaining substantive findings without
silently ruling them.

**Checkpoint group 3:** Present the audited final decomposition. The human
accepts it as the basis for downstream use or returns affected parts for repair.
Write or render the accepted output around that accepted state; output writing
does not add another checkpoint.

After acceptance, quote the owner's group-3 acceptance and the audited commit
SHA in the pull request description, confirm that merging leaves the
decomposition files under `DECOMP_ROOT` byte-identical to that audited commit
(if `main` changed any decomposition file concurrently — even if Git merges
cleanly — update on a new commit and re-audit/re-confirm affected groups rather
than transferring acceptance to unaudited bytes), and merge to the integration
branch (`main`) before any downstream handoff. The merge commit SHA and pull
request link are the accepted decomposition basis for `project-setup`; if
integration is held after group-3 acceptance, report the decomposition as
accepted at the audited commit SHA with integration pending. Carry actual source-grounded needed
inputs with the responsible consuming Deliverable, intended use/condition,
case/trigger and source location; retain unknown sources and technical holds.
Setup authors the corresponding local needs after scope exists. Do not create
producer commitments or a second authoritative dependency network during this
handoff.

Carry the Examination and Integrated Path entries with their carriers. Setup
draws on each Deliverable's expected examination when it authors verification
entries, and preserves Objective checks, the thin end-to-end path and coupled
cores for the work that uses them. Within a coupled core each member still
declares its actual needs, reciprocal ones included, in its own
`deliverable.yaml` at setup. Do not reword, drop or sequence a need to remove
a cycle; the integration owner settles order inside the core.

Carry the Product Structure, the Interface Register and Allocation as
structure the project keeps, as [the product structure](product-structure.md#handoff-to-setup)
describes. They are not Deliverables, and they cannot be deferred as one.

If accepted source material changes, identify which prior decisions depended on
it, reopen only those decisions, and refresh their dependent checks before the
next applicable checkpoint. Preserve unaffected IDs, mappings, and decisions.
