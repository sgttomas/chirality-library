---
name: construct-local-work-graph
description: Derive the relevant dependency neighbourhood and plan a route from the user's intended result to usable work.
metadata:
  kind: instruction
  surface: skill
---
# Construct a local work graph

Use this method when connected work needs a sequencing decision. A work graph
is an optional, generated view, not an authored progress record or a prerequisite
to ordinary work. The human's steering supplies the objective; deliverable files
supply current commitments, design and dependency conditions.

HELP_HUMAN, HELPS_HUMANS and WORKING_ITEMS can plan within their
[roles](execution.json). A TASK can derive an assigned part and return it
to the coordinator without delegating. A proposed route confers no authority
to start the work.

Read the affected scopes and the consumer's `deliverable.yaml`. Identify
expected inputs, uses and ordering from the accepted work independently
of the declarations found. If a setup comparison is available, compare
[the exact pairs examined](../project-setup/resources/current-project.md#check-the-selection-and-orders)
with those intended. A missing receiver, an unread order and an examined
pair with no need require different follow-up. Equal counts can hide a
different omitted pair.

Use the selected Library's [query guide](../dependency-extract/resources/tools.md)
within the read boundary. The tool needs Python 3, PyYAML, Git and a
resolvable `HEAD`. It reads declarations across the chosen project.
`neighborhood` separates inputs, outward obligations and direct
consumers. `impact` follows native consumers, including non-gating links.
Check the revision, errors and actual coverage first. On unavailable or
partial results, read the permitted sources directly and state the limits.
Distinguish a missing declaration from an unexamined source or an unknown
binding. An empty list only says that no needs were declared.

Follow each relevant case back to its source and use. Inspect the actual
input, code, checks and in-flight changes at the revision in question.
Evaluate a condition automatically only where a reliable check establishes
it. A query, matching path or merged change cannot settle suitability.
Keep reciprocal needs, triggers and holds visible. Report cycles, which can describe
iteration. `gating: false` never waives a technical condition. The
[App case](../../docs/alignment-manual/Chirality_in_Practice_Edition_3.md#graphs-and-cycles)
describes contracts that had to be settled together.

For example, a checked preliminary range of dimensions may support comparing
layouts. The supplier may in turn need the chosen layout to confirm
dimensions. Compare layouts within the range and continue unrelated work.
Hold issue of the design until the dimensions are confirmed. If the
confirmed value falls outside the range, revisit the comparison too.

Plan the smallest useful route to the intended result. Name outcomes, relevant
deliverables, required inputs, write boundaries and meaningful checks in the
assignment. Identify the evidence supporting each permitted use, what still
waits and what would resolve it. Use one integration owner and disjoint concurrent writes.
Verification and independent scrutiny follow the consequences under the
Library's `AGENTS.md`.

Update scope or dependency conditions in their source files when the
work changes them, obtaining owner decisions for reserved commitments or
criteria. Reassess the route when inputs change and recheck affected uses at
integration. Regenerate the [optional view](resources/work-graph-template.md)
when needed. Do not commit the generated view or
maintain a second status table. Code-path matches identify relevance, not
exclusive ownership or completion. PRs hold the change and verification account.

Finish when the authorized result and its required checks are established.
Return the result location, checks, findings and open decisions. No compulsory
closeout PR, receipt, MEMORY update, recovery note or handoff chain is part of
this method.
