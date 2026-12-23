---
name: project-setup-current-project
description: Prepare and check current localities from accepted scope and authorized amendments.
metadata:
  kind: instruction
  surface: reference
---
# Current PROJECT/SOFTWARE setup

Use this route for the adopted `execution/PKG-nn/DEL-nn-nn/` locality. The project
owns its commitments, paths and authority. Preserve any existing accepted layout
until a move is explicitly authorized. Resolve the commands below from the
selected Library root with actual paths and names, quoting them as needed.

## Basis and selection

Read the accepted decomposition and selected activation scope. Preserve identifiers,
names, objective/scope references, anticipated outputs, constraints and unresolved
conditions. Where the decomposition states them, also preserve each deliverable's
expected examination, objective checks with their carriers, the thin end-to-end
path and any coupled core, and the Product Structure, the Interface Register
and Allocation with each contended Module's treatment. Apply already-authorized decisions without asking again. A changed
commitment needs its actual owner decision before dependent setup; a formal
scope-change project uses its accepted amendment as that source. Do not manufacture
an amendment or lifecycle gate for ordinary factual reconciliation.

For unfamiliar software, start with [read-only orientation](software-activation.md#read-only-orientation).
Establish the [development environment](software-activation.md#initiating-the-development-environment)
before work depends on it.

Where the decomposition states a product structure, keep it as structure and
never as a deliverable's output. Place its sections, in the form the
decomposition states (a product of one Module has no Allocation), in one file,
`{EXECUTION_ROOT}/PRODUCT_STRUCTURE.md`, unless the project already keeps an
accepted structure file elsewhere. Have the project's entry instructions name
it beside the decomposition, and record each Module's code locations in it as
they are settled, as directory, package or crate roots and never file by
file. In a brownfield repository whose live boundary check validates
`Locations` and `DefinedBy` against tracked files, place not-yet-built Modules
and Interfaces (preserving each row's actual `Standing`, such as `accepted`
after group 2 or `proposed` before acceptance) in a separate non-parsed target
section of `PRODUCT_STRUCTURE.md` (keeping their `MustHold` and `ChangeRule`
visible for review), and move each row into the live parsed tables in the pull
request that creates its build unit or contract file — updating `Locations` to
the created root and `DefinedBy` from the defining `DEL-XX-YY` to the tracked
contract path (plus `Routed with:` where needed). Turn each treatment into
needs when authoring the
deliverables concerned: a deliverable that adds through an extension point
declares its need of that extension point; one that changes a Module after
another declares its need of the earlier result; one that proceeds against a
provisional Interface records the hold, and the deliverable that reconciles it
declares its need of the settled form. State in the entry
instructions that the independent review the project already requires
examines a change to a Module's Interface against what that Interface says
must hold; this adds no reviewer and no gate. Where the project's tooling
allows, establish a check that every location of product code belongs to one
Module and that dependencies run in the accepted order, with the recorded
departures excepted. Prefer native build and compiler metadata (workspace
manifests, crate or package graphs, visibility rules, package `files` and
`exports`) over a parsed Markdown mini-language, keeping `PRODUCT_STRUCTURE.md`
to coarse Module roots and structure native tooling cannot express. These
structure-specific steps apply only where the decomposition has those sections.

Inspect the relevant existing localities before writing. Classify each as absent,
structurally prepared, authored, or inconsistent from its actual files; these are
observations for this operation, not persisted lifecycle states. An existing empty
file is existing work. Preserve unrelated files, accepted evidence and explicit
holds. A conflicting identity or source stops the affected operation; continue
unaffected work where its inputs permit it. Inspect historical layouts in
place. Use the [historical fileset and four-document checks](../../../tools/scaffolding/README.md#inspect-a-locality)
for the applicable layout. For a four-document kit or a possible mix of
formats, [resolve the production format](../../scope-of-work/resources/tools.md#inspect-the-format)
before any write. Neither check authorizes creating, moving or converting a
legacy project. Legacy and DOMAIN creation are unsupported.

## Entry instructions when selected

For authorized creation or revision of a project's entry, consult
[project entry and standing instructions](project-entry.md). Preserve the
project's accepted layout until its own authority changes it, and record only
actual owner grants.

## Structural preparation

Use zsh, Python 3 and PyYAML (`PYTHON` may select the interpreter for the
shell helpers). Start at the existing, authorized execution root. Check the
accepted package and deliverable names, numeric IDs, parent and destination
before creating anything. Use only the needed operations, in order.

```sh
zsh tools/scaffolding/scaffold_package.sh --current <execution-root> <PKG-ID> <accepted-name>
zsh tools/scaffolding/scaffold_deliverable.sh --current <package-path> <accepted-DEL-ID> <accepted-name>
zsh tools/validation/check_min_viable_fileset.sh --current --prepared <DEL-path> <accepted-DEL-ID>
```

The package helper creates only the numeric package folder. The deliverable
helper creates the numeric folder and initial `deliverable.yaml` with the
numeric ID, accepted name and `needs: []`. Preserve widths and keep descriptive
ID suffixes in the decomposition. Never add a blank scope, control file,
phase folder, memory or receipt. Check each `CREATED_PATH` and compare the
actual names and paths with the accepted source. Repeating preparation must
preserve every existing file, including empty files and authored needs.

The prepared check requires the matching folder and declaration with a
nonempty name. Compare that name with the source yourself. The check also
examines scope identity if present. A conflicting identity, malformed declaration,
substituted link or wrong file type calls for refusal without writes. Leave
the target intact and report the disagreement. Creation returns 0 on success
and 2 on failure. The fileset checks return 0 for the selected stage, 1 for
a finding or operational failure and 2 for usage errors. After interruption
or an operational failure inspect any partial creation before resuming.
Return created and preserved paths and remaining conditions to the coordinator.
Never delete existing work as rollback.

A declaration with no `name` can be readable by the query tool and still
fail current preparation. If the name is missing or differs from the
accepted name, keep the file intact. Check the numeric ID and owning
folder against the accepted register. With authority to correct that
field, set only `name` to the accepted value, preserve needs, comments
and paths, and repeat the fileset check and source comparison. Otherwise
return the discrepancy to the locality owner. A needs refresh cannot
authorize a rename.

`needs: []` means no needs declared yet. Examine the scope, sources and
intended uses before concluding that no input is required.

## Production authoring and needs

For a missing contract, use `scope-of-work` `MODE=INIT` with accepted decomposition,
scope/objective references, allowed writes and `STATUS_POLICY: NO_STATUS_TOUCH`.
Author the real `ScopeOfWork.md` directly. Within a coupled core whose members integrate through
a joint pull request, scope each member's boundary exclusions to that member's
own contribution rather than forbidding partner acts required in the joint
integration, and judge the joint diff against the union of the coupled members'
scopes. An absent lifecycle file remains absent. Existing
contracts are read and reconciled; never rerun initialization over them.

Each verification entry that setup authors states its kind as `scope-of-work`
defines it, drawing on the decomposition's expected examination where one is
stated. Setup does not relabel entries in contracts it did not author.

Where the project's standing instructions call for independent scrutiny of a
class of change, for example numerical meaning, persistence, permissions or
destructive operations, someone who did not write the entry asks whether it
could pass while the criterion is unmet, before dependent implementation
relies on it; for multi-Deliverable setups, run a cross-Deliverable adversarial
`VER-*` sweep across contracts bearing on those high-consequence classes (or
`HighConsequence: yes` Modules) right at `project-setup` closeout to catch
contract reversals and cross-boundary verification loopholes before
implementation starts. A finding from this examination names the criterion at
risk and the wrong or incomplete implementation that would pass the entry as
written while missing it. Report it as blocking under the project's review
rules, and not as a note, when the case shows that the entry fails to
establish a named written acceptance criterion or contract requirement. This
is proportionate examination under the project's
own rules. It is not a setup gate and names no standing reviewer.

After authoring, the fileset check without `--prepared` also requires a scope
with matching schema, package and deliverable. Validate the contract separately.

```sh
zsh tools/validation/check_min_viable_fileset.sh --current <DEL-path> <accepted-DEL-ID>
python3 -B tools/scope_of_work/validate_scope_of_work.py <DEL-path>/ScopeOfWork.md --json --require-verification-kind
```

`--require-verification-kind` is for a contract setup authored; leave it off
for one setup did not author
([usage](../../scope-of-work/resources/tools.md#stated-kind-check)). Neither
structural result establishes that the criteria or their examinations are
adequate. Follow the scope method through its checklist and substantive review.

Once local scope exists, use `dependency-extract` to author actual inputs/use
conditions in each consumer's `deliverable.yaml`, retaining source references,
cases, unknown bindings and technical holds. Preserve unchanged needs. Update
code and check pointers separately within the authorized change when their
bindings change. Queries derive reverse links on demand.

## Check the selection and orders

First identify the expected scope and declaration IDs from the accepted
selection. List each ordered pair from the governing text, including every
adjacent pair of a longer order. Include shared files and any orders in a
single Module's Product Structure. Once scopes and needs are in place, run
the setup comparison with Python 3 and PyYAML within the allowed read scope.

```sh
python3 -B tools/validation/validate_setup_crosschecks.py <execution-root> --main-document <main decomposition document>
```

Use the [setup check's coverage and limits](../../../tools/validation/README.md#setup-cross-checks-xsu).
Compare the register, locality IDs and exact pairs actually examined with
those expected. Identify each earlier result and later consumer even when
counts match. Distinguish a missing need in a declaration read, an indirect
link, an absent receiving declaration, an unread order and prose stating no
order. The checker reads `>` and `->` in Allocation orders. An order using
`→` or `⇒` is unchecked. A nonnumeric phase hint supplies no numeric comparison. Neither
zero findings nor a count alone establishes coverage. Inspect gaps directly
where authorized and report skipped or unavailable comparisons separately.

Use `python3 -B -m tools.deliverables --project <project> check`. Replace
`check` with `neighborhood <DEL-ID>` or `impact <DEL-ID>` for the affected
work. Follow the [query prerequisites and read boundary](../../dependency-extract/resources/tools.md)
and [observation limits](../../../tools/deliverables/README.md#observation-limits).
Even a local question reads declarations across the project. If unavailable,
unauthorized or incomplete, inspect permitted sources directly and state
what could not be checked. Preserve errors and partial results. Examine the
actual input for each use before deciding [what can proceed](../../construct-local-work-graph/SKILL.md).

## Reconciliation before integration

The implementation owner names affected deliverables in each assignment; TASK
returns identify changes in meaning, evidence and remaining conditions. Compare
the actual result with its ScopeOfWork and needs before integrating it.
Use `bounded-reconciliation` for this comparison, including ordinary factual
ScopeOfWork updates within already-given authority. Preserve commitments and
acceptance criteria unless their actual decision owner has authorized a change.

If no edit is warranted, say so briefly in the return or PR. Agent 0/the
integration owner checks that the implementation and declarations agree before
merge.

Describe the change at a high level in the PR. Existing explicitly adopted
acceptance snapshots keep their standing.

## Changes and resumption

For added scope, repeat preparation and authoring only for the selected additions.
For existing scope, update meaning where authorized and verify the result. Derive
affected neighbors from actual conditions. Retiring or moving a source requires
its own authority and inspection of consumer uses; do not automatically delete
or redirect a need because a producer changes status.

After interruption, inspect actual source files and PRs to resume
the unfinished operation. A missing run log is not a blocker. Do not treat an
accepted checkpoint, file existence or an old activity record as new authority
to continue work, publish or release.

## Accepted scope amendments

Bind the exact [group 3 decision](../../scope-change/resources/current-project.md#group-3--independently-examined-poststate)
and its propagation plan before incremental setup. Prepare only authorized
additions and use `scope-of-work MODE=INIT` for their missing contracts. For
deferred MODIFY or scope-changing RECLASSIFY edits to an existing contract,
use [REVISE](../../scope-of-work/SKILL.md#revision-under-an-accepted-amendment)
with the accepted named actions, prior valid contract and hash, and exact
revision scope. Finish with `VERIFY`. If the amendment already made the
contract edit, verify the result without repeating it.

For retirement or remapping, preserve the accepted historical source and IDs,
check affected consumers, and implement only the accepted disposition. Do not
drop a need merely because its source was retired. Once the affected scope
exists, refresh changed needs with `dependency-extract`, then
[check the selection and orders](#check-the-selection-and-orders), including
the bounded query and actual consumer conditions. Reconcile in the same
change. An [independent examiner](../../audit-scope-closure/SKILL.md)
follows implementation and propagation into the receiving work. Report
outstanding actions. Product acceptance and release remain separate decisions.
