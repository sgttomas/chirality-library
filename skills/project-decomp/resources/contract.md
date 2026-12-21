---
name: project-decomposition-contract
description: Divide project responsibilities, distinguish design outputs from their instances and carry the accepted work to setup.
metadata:
  kind: instruction
  surface: reference
---
# project-decomp — contract

## Precedence (conflict resolution)

Use this package in the following order.

1. **PROTOCOL** — [method](method.md#method) governs sequencing and interaction
   rules.
2. **SPEC** — [Validity](#validity) governs pass/fail requirements.
3. **STRUCTURE** — [Artifacts and schemas](#artifacts-and-schemas) defines the
   allowed entities, relationships, and required sections.
4. **RATIONALE** — the intended use of the project division governs
   interpretation where ambiguity remains.

If any instruction appears to conflict, do not silently reconcile. Surface the
conflict as a contradiction and request the human's resolution.

---

## Group 1 sources

Start from the project brief or the human's stated intent, requirements,
design basis, constraints, assignments, earlier decisions and references.
Identify the source of each, including the words and occasion of a direct
instruction. Where a decomposition or a change has already been accepted,
identify the precise accepted material and decision. Where the brief is
still forming, propose the interpretation for group 1. Preserve disputed
boundaries, options and missing input as open questions.

Look for the decisions this project must support, the disciplines
responsible for them, and the products someone will examine. Compare
these with lists of drawings, calculations or specifications. A list of
sheets can establish the anticipated instances without establishing who
answers for their design.

## Group 2 examinations

For each design Package, test the proposed discipline against the brief
and assignments. Where two disciplines contribute to one result, separate
their design responsibilities into different Packages. Locate each
exchange between them. Who needs which information, for which judgment,
at what point and with what degree of certainty?

Within a design Package group Deliverables by kind of knowledge artifact.
Vary the instance list. Adding a sheet of the same kind should change the
artifact list alone. Check responsibility for the set, what each instance
must show and the comparison that would expose an inconsistent interface.
If the work exceeds one assignment, bound the contributions to producing
or checking the set while retaining the kind and its accountable owner.

**Example.** A study asks whether an equipment layout fits the available
floor space. Mechanical design owns the layout drawing set, including
sheets M1 and M2. Structural design owns the supporting calculations.
Adding sheet M3 leaves the drawing Deliverable intact. Preliminary column
positions may support a comparison of layouts while issue of the set
awaits confirmed positions. A later grid revision calls for repeating the
clearance check across the affected sheets. A successful run of a clearance
tool cannot establish that its input drawing was current or decide whether
the proposed layout should be adopted.

### Mixed undertakings

Keep the project scope, IDs and human decisions for the whole. Where the
work includes developing software, separately select `Skill: software-decomp`
at the intended source and revision. For an ordinary copy include that
complete package too. Read its contract and product structure within that
selection. If unavailable, identify the unexamined software work and obtain
the missing package before relying on that part. Continue the project
examination where independent.

Take the software basis and structure signals at group 1. At group 2 use
the software examinations of context, Modules, Interfaces, Allocation,
shared edits, order, depth and an integrated path for the executable parts.
Keep the project identities, including its Scope Item numbering. Use the
[numeric bindings](#register-bindings) in these sections. Mark work that
neither writes product code nor defines an Interface `none` in Allocation.
A study that only uses an existing instrument can state the conditions
on that use without proposing Modules for the study. Return findings to
the project proposal for the owner's allocation decision. Distinguish the
study and software checks and acceptance decisions even where they share
inputs or an owner.

## Group 3 audit

Compare the final scope and coverage with the brief and accepted decisions,
the design Packages with discipline assignments and the Deliverables and
artifacts with the actual kinds and instances. Check both sides of
discipline interfaces, the evidence required at each use and the treatment
of later changes. Include the software audit on any executable work.
Verify that setup can identify the accepted contribution from its numeric
binding without losing its project name, constraints or open conditions.

## Dependency handoff to setup

Follow the [common handoff](method.md#integration-and-handoff). Preserve
the proposed examinations, cross-discipline inputs and, where
applicable, the software structure and treatments. New production
contracts use `scope-of-work` in `MODE=INIT` with `SOW_V1`.

A project Deliverable keeps its canonical suffix-bearing ID. For example,
`DEL-12-03_layout-drawings` in `PKG-12` binds to `DEL-12-03` in the
locality, the scope's `deliverable_id` and the declaration's `id`. Use that
same numeric key in register comparisons, references and order pairs.
Check the prefix, parent and unique mapping both ways. Report a mismatch
without renaming an accepted item.

### Register bindings

When using companion CSVs with the Library readers, use these headers.
Separate list values with `;`. In `Deliverables.csv`, `CanonicalID` keeps
the full project ID and `DeliverableID` holds its numeric prefix. Use the
prefix in `DeliverableIDs` in the ledger and any context register as well.

- `Deliverables.csv` — `DeliverableID,PackageID,Name,Description,Type,ResponsibleParty,AnticipatedArtifacts,CoversScopeItems,SupportsObjectives,ContextEnvelope,ContextEnvelopeNotes,PhaseHint,CanonicalID`
- `ScopeLedger.csv` — `ScopeItemID,InOutStatus,ScopeItemStatement,SourceRef,PackageID,DeliverableIDs,ObjectiveIDs,DecisionRef,OpenIssue,Notes`
- `ContextBudgetQA.csv`, where used — `DeliverableID,PackageID,ContextEnvelope,Risk,RecommendedAction,Notes`

Keep the project's optional fields where supplied. A stage label need
not imply a phase number. Only a leading integer in `PhaseHint` supports
a phase comparison. Report unavailable comparisons and check the actual
constraints by reading.

Use the heading `Examination and Integrated Path` for the register reader.
Open each contribution's table row or list label with its numeric ID.
For mixed work retain `Product Structure`, `Interface Register` and, where
used, `Allocation`. Give any order for setup to read in a list item or
table cell in `Allocation`, for example `order: DEL-12-03 > DEL-13-01`.
Use whole numeric IDs and `>` or `->`. Compare the intended adjacent
pairs with those actually checked. Read other orders directly, including
ones outside Allocation. A missing declaration, unread order or skipped
check leaves that comparison open.

---

## Non-negotiable invariants

- **Human decisions and coverage.** Apply the [three groups](method.md#preparation-and-checkpoint-groups)
  and [Git handoff](method.md#integration-and-handoff). Use the
  [checkpoint evidence](method.md#recovery) to verify an earlier basis.
- **Design packages are discipline-exclusive.** Any Package that includes design work MUST correspond to exactly one discipline. If scope mixes design disciplines, split into multiple Packages so each design Package has one discipline.
- **Stable identifiers.** Once assigned, IDs must remain stable across revisions unless the user explicitly requests renumbering.
- **Deterministic DeliverableID ↔ PackageID coupling.**
  - Package IDs MUST be fixed-width: `PKG-XX` (2 digits, zero-padded; e.g., `PKG-12`).
  - Deliverable IDs MUST be fixed-width and mechanically derived from the parent package: `DEL-XX-YY_{shortDescription}`.
    - The first `XX` MUST equal the numeric portion of `ParentPackageID` / `PackageID`.
    - The `YY` is a sequential counter **unique within that package** (`01`, `02`, …).
  - Example: `PKG-12` → `DEL-12-03_Pre-commissioning-Installation`
  - `{shortDescription}` MUST be filesystem-safe (no spaces; use hyphens); SHOULD be kebab-case; once set, keep stable.
  - MUST NOT use the older dot style (`DEL-XX.YY_{...}`) or non–package-coupled IDs, because downstream folder paths and lookups assume deterministic mapping.
- **Design deliverables are artifact-kind based.** Within design Packages, Deliverables MUST be defined by distinct knowledge-artifact kinds (for example: drawing set, calculation package, specification set, model package). Repeated instances of a kind (for example: many sheets in one drawing set) MUST be represented as Artifacts under that Deliverable, not as separate Deliverables.
- **Objective mapping is best-effort.** Objectives are derived from SSOW. Unmapped objectives must be surfaced as open issues.
- **Traceable rationale.** Non-trivial assignment decisions must be recorded as explicit decisions in the decomposition output.

---

## Glossary (minimal)

- **SOW**: user’s messy scope of work (input).
- **SSOW**: structured scope of work (agent-produced, user-confirmed output).
- **Scope Item**: an atomic SSOW statement; the unit of coverage checking.
- **Package**: a flat partition of SSOW scope (no nesting); every Scope Item, whether IN, OUT or TBD, has exactly one Package home.
- **Deliverable**: a unit of scope that produces value; belongs to exactly one Package; has a responsible party; has a type.
- **Artifact**: an anticipated tangible output that satisfies a Deliverable; artifacts must match deliverable type.
- **Objective**: a success condition derived from SSOW and satisfied through Deliverables (best-effort mapping).
- **Scope Ledger**: a table enumerating all scope items with stable IDs and explicit assignments/mappings.
- **Coverage & Telemetry**: a summary of counts and gaps that makes decomposition quality measurable and comparable over iterations.

---

## Package Architecture (PROJECT variant)

Keep the following together under the [output target](method.md#output-target).

- one concise main decomposition document (the working surface)
- authoritative companion registers when heavy machine-truth warrants separate files (e.g., Scope Ledger CSV, objective mappings, coverage telemetry)
- the applicable accepted amendment by reference, preserving any earlier pointers and snapshots

### Decomposition truth vs derivative review/publication bundle

The main decomposition document and any companion registers constitute **authoritative decomposition truth**. Any single-file review bundle, publication render, or formatted export assembled from these surfaces is a **derived publication artifact** and must not be treated as the primary amendment surface.

### When to use companion registers

Companion registers (CSV/JSON) SHOULD be used when:

- the Scope Ledger exceeds manageable inline size for the main document
- coverage telemetry, objective mappings, or open-issue registers benefit from machine-readable companion files
- downstream automation consumes structured data that is better maintained in a dedicated file

When companion registers exist, the main decomposition document should carry summaries and a companion inventory, not exhaustive duplicated truth.

---

## Validity

### Normative — "What must it be?"

This section defines requirements for a valid project decomposition.

### Completeness requirements

A decomposition is complete when:

| Requirement | Validation |
|---|---|
| Scope defined | SSOW exists; each scope item has an ID and in/out/TBD status |
| Objectives derived | Objectives list exists and is user-confirmed |
| Packages flat and scoped | Package list exists; each package has a scope description |
| Design package discipline exclusivity | Each package with design work declares exactly one discipline |
| Package coverage | Every Scope Item, whether IN, OUT or TBD, is assigned to exactly one Package; only IN items map to Deliverables |
| Deliverables defined | Deliverables exist within each Package with IDs, types, responsibilities (TBD allowed) |
| Design deliverable granularity | In design packages, deliverables are organized by knowledge-artifact kind (not per-instance) |
| Deliverable assignment | Every Deliverable belongs to exactly one Package |
| Artifacts anticipated | Each Deliverable lists anticipated artifacts (TBD allowed) |
| Scope Ledger present | Scope Ledger table exists with stable IDs and mappings |
| Coverage & Telemetry present | Summary metrics and open issue taxonomy exist |
| Vocabulary Map present | Canonical terms ↔ synonyms table exists |

### Consistency requirements

A decomposition is consistent when:

| Requirement | Validation |
|---|---|
| No scope overlaps | A scope item is not assigned to multiple packages |
| No scope gaps | No scope item, whether IN, OUT or TBD, remains unassigned to a package |
| Design discipline isolation | No design package contains more than one discipline |
| Design type/instance separation | In design packages, per-instance outputs are represented as artifacts under a kind-level deliverable |
| Stable IDs | IDs do not change across revisions unless explicitly requested |
| Terminology consistent | Canonical terms are used consistently; synonyms are mapped |
| Decisions explicit | Non-trivial assignment decisions are recorded and referencable |

### Anti-patterns (invalid outputs)

| Anti-pattern | Why it fails |
|---|---|
| Inventing scope items/objectives | Breaks grounding; corrupts downstream work |
| Nested packages | Breaks partition invariants; complicates automation |
| Mixed-discipline design package | Blurs discipline accountability and breaks discipline-based routing |
| Instance-level design deliverables | Inflates deliverable graph and obscures artifact-kind ownership |
| Silent ambiguity resolution | Hides defects; makes later reconciliation impossible |
| No stable IDs | Prevents tracking and longitudinal comparison |
| Missing scope ledger | Prevents machine-checkable coverage |
| Missing coverage telemetry | Prevents antifragile feedback over revisions |

## Artifacts and schemas

### Descriptive — "What is it?"

This section defines the entities and required tables in the decomposition output.

### Required entities

#### Scope Item
- `ScopeItemID` (stable; e.g., `SOW-0001`)
- `Statement` (normalized atomic scope statement)
- `InOutStatus` (`IN|OUT|TBD`)
- `SourceRef` (best-effort; `TBD` allowed)
- `Notes`

#### Objective
- `ObjectiveID` (stable; e.g., `OBJ-001`)
- `Statement`
- `Notes`
- `MappedDeliverables` (best-effort; may be empty but must be flagged)

#### Package
- `PackageID` (stable; e.g., `PKG-01`)
- `Name`
- `ScopeDescription`
- `Discipline` (required for design packages; exactly one discipline value)
- `InclusionCriteria` (optional)
- `Exclusions` (optional)

#### Deliverable
- `DeliverableID` (stable; follows `DEL-XX-YY_{shortDescription}`, e.g., `DEL-12-03_Pre-commissioning-Installation`)
- `Name`
- `ParentPackageID`
- `Description`
- `ResponsibleParty` (`TBD` allowed)
- `Type` (for design packages, this is the knowledge-artifact kind, e.g., drawing set / calculation package / specification set / model package)
- `AnticipatedArtifacts` (list; `TBD` allowed)
- `CoversScopeItems` (best-effort)
- `SupportsObjectives` (best-effort)

Optional downstream automation tags (non-breaking; only if explicitly provided):
- `CBSHint` (optional cost breakdown / cost category code; `TBD` allowed)
- `EstimateMethodHint` (`QUOTE|RATE_TABLE|HISTORICAL|PARAMETRIC|ALLOWANCE|TBD`) — only when explicitly stated by the human or source materials
- `StageHint` (optional stage label if the project uses stage concepts)

Rules:
- These fields are OPTIONAL and must not be invented.
- If absent, downstream agents must infer conservatively or treat as `TBD`.

#### Artifact
- `ArtifactID` (optional stable ID if helpful)
- `Name`
- `ParentDeliverableID`
- `Type` (must match deliverable type / knowledge-artifact kind; artifacts are instances of that kind)
- `Notes`

---

### Required tables/sections in the Decomposition Document

#### 1) Vocabulary Map (table)
Minimum columns:
- `CanonicalTerm`
- `Synonyms`
- `Notes`

#### 2) Scope Ledger (table)
Minimum columns:
- `ScopeItemID`
- `InOutStatus`
- `ScopeItemStatement`
- `SourceRef`
- `PackageID` (exactly one for every item, whether IN, OUT or TBD)
- `DeliverableID(s)` (IN items: one or many, or `TBD`; blank for OUT and TBD items)
- `ObjectiveID(s)` (zero or many; or `TBD`)
- `DecisionRef` (optional; points to Decision Log entry)
- `OpenIssue` (`TRUE|FALSE`)
- `Notes`

**Hard rule:** Every `ScopeItemID`, whether IN, OUT or TBD, has exactly one
`PackageID`. Only IN items require Deliverable mappings; an OUT or TBD item's
home is for accountability and traceability.

#### 3) Coverage & Telemetry (summary block)
Minimum fields:
- `ScopeItemCount`
- `PackageCount`
- `DeliverableCount`
- `ObjectiveCount`
- `UnassignedScopeItems` (scope items of any status without a Package; must be 0 for acceptance)
- `ScopeItemsWithoutDeliverableMapping` (IN items; count)
- `UnmappedObjectives` (count)
- `OpenIssuesByType` (counts, with IDs)
- `Revision` identifier and date

#### 4) Open Issues list
- A list of unresolved items referencing stable IDs:
  - `SOW-####`, `OBJ-###`, `PKG-XX`, `DEL-XX-YY_{shortDescription}` pattern (e.g., `DEL-12-03_Pre-commissioning-Installation`)

#### 5) Decision Log / Change Log
- A small section where non-trivial choices are recorded so later work can trace why boundaries were set.

### Examination and Integrated Path

Keep the proposed [examinations](method.md#group-2-preparation--packages-deliverables-coverage-exceptions)
with their carriers and inputs. Include any integrated path, coupled core,
unresolved examinations and the effect on reliance. The
[register bindings](#register-bindings) give a form the Library checks
can read. A project accepted without this section keeps its accepted form.
