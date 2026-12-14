---
name: library-product-structure
description: Locate software decisions, the contracts they expose and the work that can change them.
metadata:
  kind: instruction
  surface: reference
---
# Chirality Library · Software structure

Use this maintained map alongside the [division of work](_Decomposition/PROJECT_DECOMP.md#8-deliverables-and-formation-obligations).
The [accepted basis](_Decomposition/_LATEST_ACCEPTED.md) preserves the
original design. For a change, check the actual code and the applicable
[interface](#interface-register), then follow the [allocation](#allocation)
into the responsible scopes and needs.

## Product Structure

The Library ships tools that share readers and contracts with other
repositories. The table covers executable parts. Where a method or
teaching example supplies an input, distinguish its content from the
software that reads it.

The rows describe the maintained tools. The standing `accepted` identifies
the design baseline. Verify the actual operation before relying on it.
The [earlier structure](https://github.com/sgttomas/chirality-library/blob/ec3f0bdf8d03fee36f35c3d85dd65eb1d8c4448f/execution/PRODUCT_STRUCTURE.md)
records MOD-15 through MOD-21 and IF-23 through IF-29. Those identifiers
remain reserved. Their recovery and custody conditions continue to
apply to historical material.

Locations are relative to the repository root. Several decisions
share a directory. Use the responsibility and the locality's code paths
to resolve them. A directory match alone cannot route a change. Existing
checks select paths and suites, with consequence judged by effect.

| ModuleID | Name and responsibility | Hides | StewardPackageID | DependsOn | Runtime | Locations | Standing |
| --- | --- | --- | --- | --- | --- | --- | --- |
| MOD-01 | Declarations. Read and query local needs. | YAML interpretation, path matching, graph traversal and revision basis | PKG-03 | | Python, Git | tools/deliverables | accepted |
| MOD-02 | Scope. Detect and validate a contract and support explicit conversion. | Format discrimination, sections, fence reading and source parity | PKG-03 | | Python | tools/scope_of_work, tools/validation | accepted |
| MOD-03 | Localities. Prepare and inspect selected paths. | Identity checks, safe writes and refusal | PKG-03 | MOD-01, MOD-02 | zsh, Python | tools/scaffolding, tools/validation | accepted |
| MOD-04 | Coverage. Compare decomposition, scope and declarations. | Markdown order recognition, coverage and exception reporting | PKG-03 | MOD-01, MOD-02 | Python | tools/validation | accepted |
| MOD-05 | Semantic checks. Read preserved material and examine consistency. | Matrix and register interpretation against the selected format | PKG-03 | MOD-02 | Python, Git | tools/validation | accepted |
| MOD-06 | Method descriptions. Validate roles and packages and produce the index. | Metadata parsing, eligibility, containment and navigation rules | PKG-03 | | Python | tools/validation, workflows, agents | accepted |
| MOD-07 | Selection. Resolve a declared origin, brief and resources. | Reference normalization and intersection of restrictions | PKG-03 | MOD-06 | Python | tools/workflow_runtime | accepted |
| MOD-08 | Publication boundaries. Check proposed inputs and changed material. | Revision selection, disclosure and structural checks | PKG-03 | | Python, Git | tools/validation | accepted |
| MOD-09 | Check selection. Choose and invoke applicable checks. | Profile matching, fallback and execution of selected commands | PKG-03 | | Python, Git | tools/software_workflow, tools | accepted |
| MOD-10 | Design formats. Project the supported ontology into schemas. | LinkML subset, imports and schema projection | PKG-07 | | Python | workflows/data-app-spec/formats, workflows/data-app-spec/tools | accepted |
| MOD-11 | Specification checks. Compare design, specification and frozen inputs. | Semantic rules, gap handling, trace and lock construction | PKG-07 | MOD-10 | Python | workflows/data-app-spec/tools | accepted |
| MOD-12 | Reading editions. Render a committed text and check correspondence. | Rendering, source identity and embedded resources | PKG-05 | | Python | docs/alignment-manual | accepted |
| MOD-13 | Archive. Build and examine a complete edition. | Git object selection, member comparison, modes and integrity | PKG-05 | | Python, Git | tools/release | accepted |
| MOD-14 | Hosted verification. Run the short and full routes and report failure. | Event, run and failure handling across the hosting boundary | PKG-03 | MOD-01, MOD-06, MOD-08, MOD-09, MOD-12 | Actions, shell, Python | .github/workflows, tools/software_workflow | accepted |

Within `tools/validation`, use MOD-02 for contract recognition,
MOD-03 for locality checks, MOD-04 for decomposition and setup comparisons,
MOD-05 for semantic artifacts, MOD-06 for package and role metadata,
and MOD-08 for repository and disclosure checks. In `tools/scaffolding`,
MOD-03 covers current preparation, historical inspection and the retained
snapshot helpers.

In `tools/software_workflow`, MOD-14 handles hosted events and MOD-09 handles
selection and command profiles, including the runner and profile at the
top of `tools/`. DEL-03-04 also maintains the standalone JSON and
generated-file comparisons here. Under IF-16 a completed JSON comparison
can report differences, and manifest verification covers only listed paths.

In `workflows/data-app-spec/`, MOD-10 projects schemas and MOD-11 checks
instances. MOD-06 reads their package metadata only.

`DependsOn` includes reliance on shared input contracts. Keep the scope
identity reading consistent across preparation and validation. Preserve
the distinction between a prepared folder, a matching authored identity
and a valid contract. A method source, its generated description, and
the single-root resolver must agree on the selected identity. Exercise
a combining reader separately to check precedence across origins.

Hosted verification compiles the manual renderer. The nightly route
installs its dependencies. Keep the [manual metadata test](../tools/publication/test_render_manual_metadata.py)
with that use. The [readiness helper](../tools/release/README.md#check_release_readinesspy)
runs the `python` and `all` profiles against a receiving repository and
needs its coordination tests there. It does not supply the Library's
archive verification.

## Interface Register

All entries describe the intended treatment. A single definer answers for each contract where several implementations
read it. `in step` binds to the named counterpart. `versioned` preserves earlier
readings. `frozen` preserves the relied-on record. For a named consumer,
LIB-10 applies independently of these rules. A check reports its subject,
coverage, findings and limits. An unavailable input or zero comparisons
cannot supply a passing comparison.

| InterfaceID | ProviderModuleID | Kind | Offers | MustHold | DefinedBy | ChangeRule | Standing |
| --- | --- | --- | --- | --- | --- | --- | --- |
| IF-01 | MOD-01 | stored format | `deliverable.yaml` and shared parser | Numeric binding, distinct needs, unknowns, relative paths, explicit holds and no implicit commitment | DEL-03-01 | in step with the query guide | accepted |
| IF-02 | MOD-01 | command line | Query JSON and exits | Revision, working inputs, provenance, coverage, partial errors and no writes | DEL-03-01 | in step with maintained readers | accepted |
| IF-03 | MOD-02 | stored format | Scope, historical kits and format authority | Interpret shared identity fields consistently. Preserve SOW_V1 and earlier readings. Reject incomplete, ambiguous or unauthorized mixtures. | DEL-03-01 | versioned | accepted |
| IF-04 | MOD-02 | command line | Validate, render, derive checklists or convert | Inspection preserves inputs. Conversion needs separate authority and source parity. | DEL-03-01 | in step with IF-03 | accepted |
| IF-05 | MOD-03 | command line | Package, deliverable and file checks | Explicit current creation, repeatable preservation, conflicting or old creation refused without writes, historical inspection retained | DEL-03-01 | in step with setup and IF-01 | accepted |
| IF-06 | MOD-04 | stored format | Decomposition headings, CSV fields and declared orders | Bind numeric IDs and distinguish unread syntax from examined pairs | DEL-03-01 | in step with both decomposition methods | accepted |
| IF-07 | MOD-04 | command line | Register and setup results | Identify which pairs ran and show failures, skips and recognition limits through the caller. A count alone cannot identify the pairs. | DEL-03-01 | in step with IF-06 | accepted |
| IF-08 | MOD-05 | stored format | Preserved matrices, registers and consistency inputs | Preserve original algebra, locations or their supported recovery and limits of current use | DEL-03-01 | in step with the preserved sources | accepted |
| IF-09 | MOD-06 | stored format | `agents/registry.json` and role descriptors | Identity, authority limits, explicit eligibility and role text agree | DEL-03-03 | versioned | accepted |
| IF-10 | MOD-06 | extension point | Workflow, skill and resource packages, `execution.json` | Check identities, metadata, eligible roles, command restrictions, contained resources and historical skill formats | DEL-03-03 | in step with package authoring | accepted |
| IF-11 | MOD-06 | stored format | Catalog, schema and generated index | Stable source, qualified names and discovery rules. Regenerate from sources. Keep the preserved lenses outside active discovery under Q4. | DEL-03-03 | versioned | accepted |
| IF-12 | MOD-07 | command line | Brief, policy, resolver JSON, selected sources and digests | Reject wrong origin, missing resource and retired package. Respect restrictions. Host retains enforcement. | DEL-03-03 | in step with IF-09 to IF-11 | accepted |
| IF-13 | MOD-07 | cross-repository | Selection across project, user and bundled origins | Expose collisions. Malformed higher priority blocks fallback. Test the combining reader separately. | DEL-03-03 | in step with the discovery contract | accepted |
| IF-14 | MOD-08 | command line | Read-only boundary and disclosure findings | Use identified inputs and failures. Keep sensitive material out of public results. | DEL-03-04 | in step with standing checks | accepted |
| IF-15 | MOD-09 | extension point | Check profile and suite registration | Keep supported selections, reasons and conservative fallback on unknown changes | DEL-03-04 | versioned | accepted |
| IF-16 | MOD-09 | process | Selected command invocation and result | Distinguish skipped, failed and executed checks. Profile presence conveys no permission. | DEL-03-04 | in step with IF-15 | accepted |
| IF-17 | MOD-10 | stored format | Design, pattern and specification schemas | Reproduce all projections from the ontologies. Retain versions, imports and source identities. | DEL-07-01 | versioned | accepted |
| IF-18 | MOD-11 | command line | Design and specification findings | Distinguish parse, trace, rulings, gaps and buildability even on exit zero | DEL-07-01 | in step with IF-17 | accepted |
| IF-19 | MOD-11 | stored format | Canonical specification, lock, validation and candidate manifest | Bind members, roles and hashes. Require a verifiable relative layout for build admission or refuse. Preserve the original lock. Revise as a successor. | DEL-07-01 | frozen | accepted |
| IF-20 | MOD-12 | command line | Self-contained reading edition and comparison | Match committed Markdown, basis and resources. Preserve unaffected editions. | DEL-05-01 | in step with the renderer and edition sources | accepted |
| IF-21 | MOD-13 | cross-repository | Named archive, notices and checksum | Complete committed paths, bytes, modes, links, licence and identity survive extraction | DEL-05-01 | frozen | accepted |
| IF-22 | MOD-14 | network | Hosted events, check results and failure notification | Keep required checks and failure handling under standing authority | DEL-03-04 | in step with the configured host | accepted |

## Allocation

This table assigns responsibility for changing or removing software. Existing behaviour that meets its contract can be reused. Reading
a file, supplying content in an existing format, testing a command or
writing a method alone puts no code in a Module.

| DeliverableID | Where software work lands |
| --- | --- |
| DEL-01-01 | MOD-06 changes (catalog navigation) |
| DEL-02-01 | none |
| DEL-02-02 | none |
| DEL-02-03 | none |
| DEL-03-01 | MOD-01 defines, MOD-01 changes, MOD-02 defines, MOD-02 changes, MOD-03 defines, MOD-03 changes, MOD-04 defines, MOD-04 changes, MOD-05 defines, MOD-05 changes |
| DEL-03-02 | none |
| DEL-03-03 | MOD-06 defines, MOD-06 changes, MOD-07 defines, MOD-07 changes |
| DEL-03-04 | MOD-08 defines, MOD-08 changes, MOD-09 defines, MOD-09 changes, MOD-14 defines, MOD-14 changes |
| DEL-03-05 | none remaining (withdrawal allocation in the earlier structure) |
| DEL-04-01 | none |
| DEL-04-02 | none |
| DEL-04-03 | none |
| DEL-05-01 | MOD-12 defines, MOD-12 changes, MOD-13 defines, MOD-13 changes |
| DEL-05-03 | none |
| DEL-06-01 | none |
| DEL-06-02 | none |
| DEL-06-03 | none |
| DEL-07-01 | MOD-10 defines, MOD-10 changes, MOD-11 defines, MOD-11 changes |
| DEL-07-02 | none |
| DEL-08-01 | none |
| DEL-08-02 | none |

### Shared changes

| ContendedModules | Contributors and treatment | What must survive |
| --- | --- | --- |
| MOD-06, two deliverables in two packages | order: DEL-03-03 > DEL-01-01 | First try the agreed representation through generator, resolver and affected readers. Only then change production navigation. Recheck both together with the selected packages. |
| MOD-09, withdrawal comparison | order: DEL-03-04 > DEL-03-05 | Compare retained selection and registered commands before and after removing standalone discovery. Keep the shared profile and callers. |

The orders concern the stated edits. An early experiment can use copies.
Keep each removal and dependent edits together at integration. A tested
reader can precede the content change only while it still reads the
earlier content. If it cannot, stage both for one coordinated change.
Hold an incompatible change for a supported path or adapter.

- **Authored sources.** DEL-01-01 owns `workflows/catalog.yaml` and
  navigation in the entries. DEL-02-01 owns the meanings and values in
  `agents/registry.json` and the standing rules. DEL-03-03 owns the
  metadata contracts, catalog tests and generator. A package maintainer
  supplies package content. DEL-03-05 removes selected packages and
  changes the corresponding tool registry entries. Agent 0 combines
  overlapping edits once, including the relevant guidance from
  DEL-04-01, DEL-06-03 and DEL-05-01. Preserve the recovery references
  when a historical entry changes.
- **Check selection.** DEL-03-04 alone integrates changes to
  `pyproject.toml`, `tools/tools-test-routing.json`, the runner and
  hosted workflows. Check inclusions, exclusions, unknown paths and the
  full route against retained tests. Preserve `data-app` dependencies,
  manual rendering and legitimate uses of profile utilities. A change
  to a required check remains the owner's decision.
- **Derived and captured material.** DEL-03-03 regenerates the index once
  from the assembled sources of each change. DEL-07-01 regenerates schemas
  from the ontologies. DEL-05-01 checks reading editions after source
  changes. Never hand-merge those outputs. A historical example, oracle,
  human ruling or reviewed equation has its own provenance. Changing
  one requires grounds independent of the result under test.
