# Current PROJECT/SOFTWARE setup

Use this route for the adopted `execution/PKG-nn/DEL-nn-nn/` locality. The project
owns its commitments, paths and authority. Preserve any existing accepted layout
until a move is explicitly authorized; do not infer conversion from reading this
method. The phase/control-file and DOMAIN routes are the separate, explicitly
selected `project-setup-retained` workflow.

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
to coarse Module roots and structure native tooling cannot express. For a
software project standing up or operating its post-setup development
environment (boundary and comment controls, fast diff-routed PR gate,
anti-vacuity coverage/mutation checks, and adversarial gate-attack suite),
follow [software activation](software-activation.md). A decomposition
accepted without these sections needs none of this.

Inspect the relevant existing localities before writing. Classify each as absent,
structurally prepared, authored, or inconsistent from its actual files; these are
observations for this operation, not persisted lifecycle states. An existing empty
file is existing work. Preserve unrelated files, accepted evidence and explicit
holds. A conflicting identity or source stops the affected operation; continue
unaffected work where its inputs permit it.

## Entry instructions when selected

For authorized creation or revision of a project's entry, consult
[project entry and standing instructions](project-entry.md). Preserve the
project's accepted layout until its own authority changes it, and record only
actual owner grants.

## Structural preparation

Apply the selected library's `preparation` instructions. Current helper calls are:

```sh
zsh tools/scaffolding/scaffold_package.sh --current <execution-root> <PKG-ID> <accepted-name>
zsh tools/scaffolding/scaffold_deliverable.sh --current <package-path> <accepted-DEL-ID> <accepted-name>
zsh tools/validation/check_min_viable_fileset.sh --current --prepared <DEL-path> <accepted-DEL-ID>
```

Use actual values rather than the illustrative placeholders. Python 3/PyYAML
are required; `PYTHON` selects an interpreter with those dependencies.

The package helper creates only the numeric package folder. The deliverable helper
creates its numeric folder and an initial `deliverable.yaml` with the
accepted identity/name and `needs: []`. It preserves existing content and reports
only paths it created. A suffix-bearing accepted description remains in the
decomposition; it does not create another directory level or duplicate suffix.

These helpers create no `_STATUS.md`, `_CONTEXT.md`, `_REFERENCES.md`, `_SEMANTIC.md`,
phase directories, memory file or blank `ScopeOfWork.md`. No need completeness,
readiness, lifecycle or acceptance follows from an empty needs list or a pass.

## Production authoring and needs

For a missing contract, use `scope-of-work` `MODE=INIT` with accepted decomposition,
scope/objective references, allowed writes and `STATUS_POLICY: NO_STATUS_TOUCH`.
Author the real `ScopeOfWork.md` directly, then validate its format and content
with the method's tools. Within a coupled core whose members integrate through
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

After authoring, check the current locality without `--prepared`; this checks
presence and identity, separately from substantive ScopeOfWork validation:

```sh
zsh tools/validation/check_min_viable_fileset.sh --current <DEL-path> <accepted-DEL-ID>
python3 tools/scope_of_work/validate_scope_of_work.py <DEL-path>/ScopeOfWork.md --json --require-verification-kind
```

`--require-verification-kind` is for a contract setup authored; leave it off
for one setup did not author
([usage](../../scope-of-work/resources/tools.md#stated-kind-check)).

Once local scope exists, use `dependency-extract` to author actual inputs/use
conditions in each consumer's `deliverable.yaml`, retaining source references,
cases, unknown bindings and technical holds. Preserve unchanged needs. Update
code/check pointers when their useful bindings change. Queries derive reverse
links and relevant neighborhoods; there is no second dependency register.

Use `python3 -m tools.deliverables --project <project> check` and a bounded
`neighborhood`, `impact` or `touches` query where applicable. The current query
CLI requires Git/HEAD and PyYAML. If unavailable, inspect sources directly and
state the limit. A successful query cannot decide suitability or acceptance.

Once authoring and needs are in place, run the setup cross-check once:

```sh
python3 tools/validation/validate_setup_crosschecks.py <execution-root> --main-document <main decomposition document>
```

Its [usage contract](../../../tools/validation/README.md#setup-cross-checks-xsu)
states what it reads, what it leaves uncompared and how it exits. It finds the
main document and its Allocation section as the decomposition's structure
checks do (family `STR`, with its own
[usage contract](../../../tools/validation/README.md#decomposition-structure-checks-str)).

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

When `scope-change` hands an accepted current-project amendment back, this is
the incremental setup route; the `INCREMENTAL` control-file profile of
`project-setup-retained` is not selected implicitly. Bind the exact group-3 accepted amendment and its
propagation decisions before setup. Prepare only accepted ADD localities, then
use `scope-of-work INIT` for their missing contracts. For deferred MODIFY or
scope-changing RECLASSIFY contract edits, use current-project `REVISE` with the
accepted named actions, prior valid contract/hash and exact revision scope.
If the amendment already made the contract edit, verify it rather than repeat it.

For retirement or remapping, preserve the accepted historical source and IDs,
check affected consumers, and implement only the accepted disposition. Do not
create status/control files or infer a reopening from an issued library edition.
Use `dependency-extract` for affected native needs and `audit-dep-closure` for a
bounded query over the resulting declarations. For implementation and
propagation closure, use the current-project route of `audit-scope-closure`.
Report remaining obligations explicitly. Obtain the required product acceptance
and release decisions separately, and keep changes within the authorized scope.
