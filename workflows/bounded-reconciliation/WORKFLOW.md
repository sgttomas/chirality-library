---
name: bounded-reconciliation
description: Compare affected deliverable commitments, design and dependency conditions with a concrete result and make warranted source edits.
metadata:
  kind: instruction
  surface: workflow
---
# Bounded reconciliation

Use this method when a change may leave its current deliverable documents out of
step with the result. Reconcile as the work develops and before integration;
this is a bounded comparison, not a separate compulsory ceremony or corpus audit.
Perform warranted edits in the PR doing the work. The implementation owner carries
the requirement into bounded assignments and owns it through repairs; the
integration owner checks the combined result before merge.

Identify the affected deliverables, actual candidate, relevant consumers and
permitted scope from the assignment and diff. Read their ScopeOfWork, the code
it represents and dependency conditions. Follow only the sources needed to establish the
meaning of the affected commitment or interface. During migration, existing
CSV dependencies remain source inputs until their replacement is available.

Compare the documents with implementation and meaningful verification, under
[the scope leads](../scope-of-work/WORKFLOW.md#what-a-scope-says). Separate
missing behaviour from stale description and missing evidence. A passing rerun
alone does not explain how a known defect was repaired.

Correct ordinary factual descriptions and dependency conditions within the
assignment, including a need this work showed to be wrong or missing, or to no
longer apply. Decisions edit the current text they govern. Preserve commitments,
acceptance criteria, explicit holds and product boundaries; bring a changed
commitment, unresolved intent or code outside the deliverable's identity to the
owner as a concrete choice and consequence. Do not turn incidental
implementation detail into another continuing documentation obligation.

Reconcile a scope only if the thing being made materially changed, or its
description within the six parts is materially wrong. Keep `code_paths` and check pointers accurate
when their bindings change, even when the need conditions remain unchanged.

When later work with authority to change that commitment intentionally
supersedes behaviour stated by an earlier deliverable's acceptance criterion,
amend or retire the earlier criterion in the same pull request (or through the
project's scope-change route where adopted) and update any required check that
names it as what it holds. A bounded post-merge defect repair or gate-hardening
change needs no new deliverable wrapper: carry it as its own bounded repair
(never inside another active deliverable's pull request whose boundary excludes
that repair), keep it within its assigned scope without encroaching on work
reserved to another deliverable, cite the repaired deliverable or defect, land
the defect check, and reconcile affected scopes or pointers only where they
changed.

Check the changed documents together with affected consumers. Where a comparison
finds no warranted edit, report that result without creating a record. Where it
finds unfinished required work, repair it within authority or report the specific
obstruction; moving it to another list does not complete it.

Return the changed locations, checks, findings and open decisions. The PR is the
change record. This comparison does not itself declare acceptance or release.
