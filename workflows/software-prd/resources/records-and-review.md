# software-prd — records, review, and handoff

These specimens support the `software-prd` method. Field names and illustrative
IDs are local examples, not additions to Chirality's global schemas or
decomposition identifiers. The required Git and pull request records are
defined in the [contract](contract.md). Do not commit a separate working-record
file or snapshot folder; carry the source summary, checkpoint notes, and review
references in the pull request description and review returns.

## Source treatment

When summarising sources in the pull request description or review brief, state
each source's role and limits explicitly:

| Source | Contribution | Treatment |
|---|---|---|
| Recorded owner direction, identified passage | Protect manual work while a proposal is inspected | Use as intent; proposed technical wording remains reviewable |
| Existing history specification, identified accepted revision | Behaviour the extension must preserve | Use within its stated scope; examine later amendments |
| Prototype result, identified candidate and scenarios | Demonstrates separate preview in the exercised cases | Use as limited evidence, not production qualification |
| Earlier agent proposal | A considered alternative | Context only unless a human decision adopts it |
| Referenced interface document not yet accessible | Possible external constraint | Hold dependent claims; record the access or clarification needed |

"Use" identifies a role in the authoring basis. It does not make every
statement in a source true or resolve a conflict with a higher-priority
instruction. Keep the reason for withholding or limiting material where a later
writer might otherwise revive it.

## Requirement and open-question relationship

In the editor illustration, a PRD-local requirement could state:

> When the user rejects an unapplied proposal, the editor leaves the live document, including manual work performed while the proposal was open, unchanged. The preservation account identifies which editing-state properties are included. The intended benefit is that users can keep working while considering assistance.

Until the relevant properties are defined, the statement remains incomplete in
that respect. Its source is the owner's preservation intention; it is not
evidence that the implementation satisfies it. A related open question might
read:

```text
Question: Which editing-state properties must rejection preserve?
Basis:    <owner direction and applicable product specification>
Affected: Rejection behaviour, history integration, validation scenarios
Work:     Inspect current editing state and prepare a proposed boundary.
Owner:    <actual responsible design participant>
Needed:   Before accepting the preservation account on which FEED relies.
Status:   Open; no accepted answer recorded.
```

Another question, such as the internal mechanism for comparing revisions, may
remain for later design if its constraints and consequences are clear. Treat
each according to its effect on the proposed reliance.

## Bounded review brief

The reviewer needs the actual candidate commit and its sources rather than only
the author's summary of why it is good.

```text
Undertaking: Examine this complete PRD candidate for use in FEED.
Candidate:   <PRD_TARGET, any normative annexes, and PR head commit SHA>
Basis:       <original directions, accepted constraints, source summary>
Focus:       Intended use; inherited commitments; boundaries; observable
             outcomes; open choices; unsupported claims; cross-section fit.
Writes:      <review return only; read-only on repo files>
Return:      Coverage, findings with file/line locations, missing inputs,
             proposed treatment, and limitations of the examination.
Authority:   No PRD edits, human dispositions, or acceptance claims.
```

An agent reviewer reports what it examined and what it found. A human review
has its own competence and decision scope. Neither should be represented by the
other. When a fresh review instance cannot be launched, record that fact and
retain the pending review obligation rather than impersonating another reviewer
in the same context.

Useful finding categories inherited from the DBM practice are:

| Category | Examination |
|---|---|
| Incorrect | Does the statement contradict the applicable basis? |
| Unsupported | Is a factual assertion or claimed feasibility unsupported? |
| Missing | Has a material obligation or qualification disappeared? |
| Flattened | Has a proposal, assumption, conflict, or TBD become settled prose? |
| Outdated | Has superseded material been restored? |
| Incomplete | Is the topic present but insufficiently developed for the next use? |

These categories guide the review; they do not determine a human disposition. A
legitimate proposed capability is not "unsupported" merely because it is not
built. Its status, reason, constraints, and unresolved feasibility must be
expressed honestly. The reviewer should not force every proposal into the form
of a proven existing fact.

For each substantive finding, identify the candidate passage, source or missing
grounds, consequence, proposed response, and disposition status. Apply the
project's standing review rules (such as the Finding Rule and bounded review
rounds where adopted). Repair mechanical or editorial defects within authoring
discretion. Record a decision about scope, an accepted constraint, or
consequential uncertainty only from the actual human response. Verify
corrections against the updated commit SHA and assess their effect on related
passages.

## Candidate and acceptance identity in Git

The [contract](contract.md) defines the Git-native candidate and acceptance
record:

- The pull request head commit SHA identifies the exact examined candidate
  (`PRD_TARGET` and any normative annexes).
- The pull request description holds the selected workflow identity and Library
  revision (or workflow digest), checkpoint A note, source summary, review
  evidence, and the checkpoint B acceptance block quoting the owner's actual
  words — keeping acceptance outside the PRD text itself.
- The merge commit SHA on the integration branch (`main`) binds the accepted
  bytes once verified byte-identical to the examined head commit, and
  `PRD_TARGET` on `main` is the current accepted basis. If checkpoint B
  accepted the examined head commit while merge is held, report accepted at the
  examined head SHA with integration pending and the predecessor on `main`
  still current.

If the human accepts only a feature within a broader document, name that
portion and its common constraints in the checkpoint B block, and keep
unaccepted or excluded material out of `PRD_TARGET` or clearly marked to match
that block; do not present the remainder as accepted or consume it during FEED.

## Pause, resumption, and return

Before a meaningful pause, push the current branch and record known sources,
explicit decisions, open findings, unresolved questions, and the next proposed
work on the draft pull request. A suggested next action belongs to the outgoing
agent; it does not become the owner's instruction through repetition.

On return, inspect the actual branch, pull request, and `main` commit before
relying on earlier notes. New sources, concurrent changes, or a later human
decision may invalidate part of the earlier preparation. Reopen the affected
work and preserve the rest. Do not manufacture an accepted predecessor,
completed setup, or project DAG when the undertaking has not reached that
point.

The final return states whether the result is a draft, review-pending
candidate, human-accepted basis, human-accepted limited basis, returned
candidate, or stopped undertaking. These are descriptive outcomes, not new
deliverable lifecycle states. Include the `PRD_TARGET` path, merge or head
commit SHA, pull request link, acceptance scope, current source and review
limitations, and open work with its owners. Do not start FEED without the
applicable human direction.
