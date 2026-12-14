---
name: reconciliation-representation-migration
description: Check preservation in a separately authorized conversion of deliverable formats.
metadata:
  kind: instruction
  surface: reference
---
# Check a conversion only when selected

Inspection never authorizes conversion. For an authorized change of form,
`scope-of-work` governs production. Add these checks to the [comparison](method.md).
Keep the original sources, identities and acceptance evidence intact.

Trace every source claim by path, section and content to exactly one
disposition. Preserve every link through splits and merges. Check the
inverse mapping for omissions and additions. A new identifier cannot
establish equivalence. A change of meaning needs its own authority.

For conversion of four documents to `SOW_V1`, check all four source hashes,
the candidate, finalization report and clean production hashes, and the
candidate compound IDs. Account for each claim as preserved, merged, split,
superseded, deferred or in conflict. Verify that deterministic finalization
kept migration evidence outside the clean scope. Only the checked clean
version can enter an authorized atomic replacement. Stop on loss, unresolved
discrepancies, mixed formats without authority or an unverified rollback.

## When a package has already had full independent verification

The earlier [batch limits and examination rules](https://github.com/sgttomas/chirality-library/blob/library-v3.11.0/workflows/reconciliation/resources/representation-migration.md)
apply to conversions pinned to them. For those batches only, WORKING_ITEMS
may limit a redundant third examination of individual members after complete
deterministic checks and fresh independent verification of every member.

Recheck every manifest, path, member, result, mapping, hash, replacement
and inverse, preserved control and actual write. Check apply, target and
rollback simulations for every member. Reproduce all exceptions, including
disagreements, retries, repairs, unknowns and waivers, and at least the
numerically last clean member of each package. Expand for risk. Any exception
or failed aggregate or sample check requires full reproduction of the
affected package across batches. Preserve the finding and its resolution.
