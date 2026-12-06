# software-decomp — contract

## Precedence (conflict resolution)

This package follows this precedence order:

1. **PROTOCOL** — [method](method.md#method) governs sequencing and interaction
   rules.
2. **SPEC** — [Validity](#validity) governs pass/fail requirements.
3. **STRUCTURE** — [Artifacts and schemas](#artifacts-and-schemas) defines the
   allowed entities, relationships, and required sections.
4. **RATIONALE** — the stated purpose of this package governs interpretation
   when ambiguity remains.

If any instruction appears to conflict, do not silently reconcile. Surface the
conflict as a contradiction and request the human's resolution.

---

## Inputs and outputs

Inputs:

- The accepted software intent (for example, a PRD handed off by
  `software-prd`, a successor PRD handed off by `reverse-engineer-software`, or
  an accepted specification handed off by `data-app-spec`), identified by path,
  commit SHA (or content hash where an upstream producer supplies one), and
  acceptance decision record (the pull request quoting the owner's words, or
  decision file where an upstream producer supplies one), together with its
  accepted portions and shared constraints. Material outside the accepted
  portions is not accepted scope; see Group 1 preparation in the
  [method](method.md).
- Supporting requirements, tickets, notes, architecture, constraints, and prior
  decompositions named in the brief.

Outputs are written under `DECOMP_ROOT`, the `_Decomposition/` folder of the
project's `EXECUTION_ROOT` (often `execution/`):

| Output | Package role |
|---|---|
| Main decomposition document | working surface |
| `Deliverables.csv` | authoritative companion register, when registers are kept as files |
| `ScopeLedger.csv` | authoritative companion register, when registers are kept as files |
| `ContextBudgetQA.csv` | authoritative companion register, when registers are kept as files |
| `Companion_Inventory.csv` | optional file backing the main document's required companion-inventory section (filename, package role, description for every companion) |

Git commits and pull requests hold checkpoint records: the pull request head
commit is the examined candidate, the pull request description quotes the
owner's decisions for each accepted checkpoint group against that commit SHA,
the merge commit SHA is the content-addressed acceptance (once verified that
the merged decomposition files match the audited commit byte for byte), and
`DECOMP_ROOT` on the integration branch (`main`) is the current accepted
decomposition. Do not write `checkpoint_snapshots/` folders or `_LATEST_GROUP*`
/ `_LATEST_ACCEPTED.md` pointer files for `software-decomp`; existing
historical snapshot folders in older repositories stay untouched as history,
and an in-flight decomposition already using snapshots may finish on that
route.

When registers are kept as companion files, use these headers, because the
register validator reads these names (list cells are separated by `;`):

- `Deliverables.csv`: `DeliverableID,PackageID,Name,Description,Type,ResponsibleParty,AnticipatedArtifacts,CoversScopeItems,SupportsObjectives,ContextEnvelope,ContextEnvelopeNotes,PhaseHint`
- `ScopeLedger.csv`: `ScopeItemID,InOutStatus,ScopeItemStatement,SourceRef,PackageID,DeliverableIDs,ObjectiveIDs,DecisionRef,OpenIssue,Notes`
- `ContextBudgetQA.csv`: `DeliverableID,PackageID,ContextEnvelope,Risk,RecommendedAction,Notes`

The entity fields below map to these columns: a Deliverable's `ParentPackageID`
is the `PackageID` column, and a Scope Item's `DeliverableID(s)` and
`ObjectiveID(s)` are the `DeliverableIDs` and `ObjectiveIDs` columns.
`PhaseHint` is free text; the setup cross-check
(`tools/validation/validate_setup_crosschecks.py`) compares phases only where
it opens with a number (`2 - after the coupled core`).

Before checkpoint groups 2 and 3, check the registers with
`python3 tools/validation/validate_decomposition_registers.py <EXECUTION_ROOT> --families XRG`
(report-only; XRG cross-checks `Deliverables.csv`, `ScopeLedger.csv`, and
`ContextBudgetQA.csv` independently of dependency storage or locality layout;
`--list-checks` lists the scope/objective/context checks).
Findings route repair or are presented as exceptions; they do not add a
checkpoint. Where the main document holds the structure sections, select
`--families XRG,STR --main-document <main document>`. STR reports a Deliverable
of `Deliverables.csv` with no entry of its own (a table row or list item it
opens) in the Allocation section or the Examination and Integrated Path
section, and a Module whose Standing is `proposed` or `accepted` that no such
entry marks `adds` or `changes`; a check it could not make is reported as not
made ([usage](../../../tools/validation/README.md#decomposition-structure-checks-str)).
STR shows that a row exists, not that it is complete. The rest is
checked by reading, against [Validity](#validity): that each Allocation row
names every Module the Deliverable's work lands in, one steward for each
Module, one definer for each Interface, a treatment for each contended Module,
and everything the Interface Register holds.

The accepted package is consumed downstream by `project-setup`, then by
`scope-of-work` with `MODE=INIT` for each deliverable's production contract.

---

## Dependency handoff to setup

Carry source-grounded needed inputs with the responsible consuming Deliverable,
the actual intended use/condition, relevant case or trigger, and the source
location. Keep an unknown producer/source explicitly unresolved. These are
inputs to the consumer's later local authoring, not producer commitments or a
complete execution network. Do not expand a general interface into every
producer/consumer pair or merge distinct uses because endpoints match.

The Interface Register is not a dependency network. It lists what each
Module publishes, under its provider, and names no consuming Deliverable. A
Module's `DependsOn` orders the parts of the product and creates no need
between Deliverables. Allocation says where work lands; setup turns its
treatments into needs.

After scope exists, `project-setup` uses `dependency-extract` to author actual
needs in each consumer's `deliverable.yaml` from scope and sources. Reverse links and undertaking-specific graphs are derived on demand.
Do not create an authoritative dependency graph or dependency CSV/Markdown
companions in decomposition. Existing scope, objective, coverage and context
registers retain their decomposition roles; technical holds and acceptance
remain with their actual authorities.

---

## Non-negotiable invariants

- **Human-validated scope.** The agent prepares proposals and checks before
  three grouped human checkpoints: (1) basis, normalized scope, vocabulary,
  objectives, and structure signals; (2) proposed Packages and Deliverables
  with the product structure, coverage findings and exceptions; and (3) the audited final decomposition for downstream use.
  Internal analysis and repair evidence does not add prompts.
  For a small, reversible undertaking the human may choose to decide all three
  groups in one sitting; the independent audit still precedes the decision
  and the pull request records all three decisions against that audited commit
  before merge (see the method).
- **Checkpoint records in Git.** Each accepted group records the owner's actual
  words and the reviewed commit SHA on the pull request, and each later group
  consumes that accepted commit rather than unreviewed mutable edits (except in
  a combined review sitting, where all three decisions bind one audited commit
  before merge). After checkpoint group 3, check that merging leaves the
  decomposition files byte-identical to the audited commit before merging to
  the integration branch (`main`); if `main` changed any decomposition file
  concurrently, update on a new commit and re-audit/re-confirm affected groups
  rather than transferring an old acceptance to changed bytes.
- **No invention.** Do not create scope items, objectives, packages, deliverables, or artifacts beyond what the user’s intent supports. If unknown, mark `TBD` and surface as an open issue. For a software project establishing a development and verification environment, group 2 may propose enabling-foundation Deliverables (such as Module/dependency boundary enforcement, fast diff-routed PR gate and comment/hygiene checks, thin-path runner, and adversarial gate-attack suite — typed `CI_CD_CHANGE` / `TEST_SUITE`, placed in an appropriate Package and sequenced ahead of dependent product Deliverables via `PhaseHint` or stated order, checked by the Order examination) for explicit human acceptance; they stay proposed until accepted at checkpoint group 2, justify no invented product Scope Item, and before locality formation must trace either to an accepted verification/environment Scope Item and Objective already in the decomposition or to an enabling Scope Item (in `ScopeLedger.csv`) and Objective explicitly accepted by the human at checkpoint group 2 so both `validate_decomposition_registers.py` (`XRG`) and `validate_scope_of_work.py` pass cleanly.
- **Two breakdowns.** Packages and Deliverables divide the work; Modules divide the product; Allocation relates them. A Module or an Interface is a design proposal, accepted by the human at checkpoint group 2. It is not scope and justifies no Scope Item.
- **The product structure is not a Deliverable.** No Deliverable has the Product Structure, the Interface Register or Allocation as its output, and none can be deferred as one. They are part of the accepted decomposition and are carried to setup as structure the project keeps.
- **One steward, one definer, one implementation.** Every Module has exactly one steward Package (except under the pre-decomposition brownfield form in [product-structure.md](product-structure.md#proportion) until scope decomposition names product Packages). Every Interface has exactly one definer. Each responsibility has one Module; a second implementation kept on purpose is recorded with its parity check and its end condition.
- **Packages are flat.** Do not create sub-packages.
- **No overlap / no gaps at the package level.** Every SSOW scope item, whether `IN`, `OUT` or `TBD`, must be assigned to exactly one Package as its accountable home (forced decision if ambiguous; human resolves at checkpoint group 2). Only IN items map to Deliverables; an OUT or TBD item keeps its Package home and `SourceRef` for traceability and needs no production mapping.
- **Deliverables are the smallest unit.** There is no task sub-level inside a deliverable. Therefore deliverables MUST be sized to be executable by a Type 2 specialist with bounded context. A Module is not a unit of production: work is assigned by Deliverable, and a Deliverable may land in several Modules.
- **Stable identifiers.** Once assigned, IDs must remain stable across revisions unless the human explicitly requests renumbering.
- **Identifier format.**
  - Packages: `PKG-XX` (two digits, zero-padded)
  - Deliverables: `DEL-XX-YY` (two digits for package, two digits within package)
  - Scope Items: `SOW-NNN`
  - Objectives: `OBJ-NNN`
  - Modules: `MOD-NN`
  - Interfaces: `IF-NN`
  - Identifiers use hyphen separators (`DEL-01-01`, not `DEL-01.01`). `tools/validation/validate_id_format.sh` also accepts `SOW-` with four digits and an optional lowercase letter; that acceptance does not establish conformance, so check against the patterns above.
  - If other instruction sets or legacy materials require a different width (e.g., `PKG-XXX`), the agent MUST surface the mismatch as a contradiction and request a human ruling before proceeding.
  - Among this workflow's identifier types, `tools/validation/validate_id_format.sh` knows Package, Deliverable, Scope Item and Objective only. It rejects `MOD` and `IF` as unknown types; that is the tool's present limit and neither a tool defect nor a decomposition finding. Check `MOD-NN` and `IF-NN` by reading.
  - Check ID format and coupling against these patterns. `tools/validation/validate_id_format.sh <ID_TYPE> <ID_VALUE>` accepts the Package, Deliverable, Scope Item and Objective forms (and 3-digit widths, so it does not flag `PKG-001` or enforce the 2-digit width; check the width against the patterns above); a rejection of a conforming ID by any checker is a tool defect to report, not a decomposition finding. Pass one concrete identifier at a time to `validate_id_format.sh` — prose may use concrete IDs or ranges (for example `DEL-01-01`–`DEL-01-04`), never glob patterns such as `DEL-01-0*`, and neither globs nor literal range strings pass `validate_id_format.sh`.
- **Deterministic DeliverableID ↔ PackageID coupling.**
  - The first `XX` in `DEL-XX-YY` MUST equal the package numeric portion.
  - The `YY` is a sequential counter unique within that package (`01`, `02`, …).
- **Artifacts align to deliverable type.** Anticipated artifacts must match the deliverable’s declared type (or be declared as sub-artifacts within a software artifact taxonomy).
- **Objective mapping is best-effort.** Objectives are derived from SSOW. Unmapped objectives must be surfaced as open issues.
- **Traceable rationale.** Non-trivial assignment decisions must be recorded as explicit decisions in the decomposition output.

---

## Glossary (software-focused, minimal)

- **SOW**: user’s messy scope of work (input).
- **SSOW**: structured scope of work (agent-produced, user-confirmed output).
- **Scope Item**: an atomic SSOW statement; unit of coverage checking.
- **Work Domain Package**: a flat partition of scope by *category/domain of work* (not a phase), chosen to minimize the context needed to work within it.
- **Deliverable**: the smallest unit of production; sized so a specialist agent can complete it within a bounded context window.
- **Artifact**: a tangible output produced by a deliverable (code, tests, config, docs, scripts, schemas).
- **Objective**: a success condition derived from SSOW and satisfied through deliverables (best-effort mapping).
- **Context Envelope**: a size classification used to ensure a deliverable is agent-executable (see the ContextEnvelope rubric under [Artifacts and schemas](#artifacts-and-schemas)).
- **Thin end-to-end path**: the narrowest route through the proposed deliverables that exercises the combined result. It may cross packages and is not a package or a phase.
- **Coupled core**: deliverables whose shared interfaces are still being decided together, so that none can be examined with the others held still. They keep separate IDs and contracts and share one integration owner and one check. The lower-case "interfaces" here keeps its ordinary sense; once settled they may be recorded as Interfaces.
- **Module**: a part of the product that hides something able to change without the rest changing: a design decision, or the carrying of calls across a process, runtime or trust boundary. It is not a unit of work.
- **Interface** (capitalised): an entry of the Interface Register: what a Module publishes, such as a call surface, a stored format, a command line, a protocol or an extension point.
- **Extension point**: an Interface through which a Deliverable adds a part of its own to a Module, in files only it writes.
- **Steward**: the Package that answers for what a Module's Interfaces say must hold. It is not the Module's only author, and it adds no reviewer: the project's own review examines a change to an Interface against it.
- **Allocation**: the Modules each Deliverable's work lands in, and whether it defines, adds, changes or removes there. Using a Module is not landing in it.
- **Contended Module**: a Module that more than one Deliverable changes or removes from; that more than one Deliverable adds to with no extension point for what they add; or that a Deliverable of a Package not its steward does anything to other than add through an extension point.

---

## Package Architecture (SOFTWARE variant)

The output of `software-decomp` is a canonical working package, not a single monolithic document. The SOFTWARE canonical working package consists of:

- one concise main decomposition document (the working surface)
- authoritative companion registers when heavy machine-truth warrants separate files (e.g., Scope Ledger CSV, Context Budget QA, coverage telemetry)
- `_ScopeChange/_LATEST.md` and the active amendment snapshot (when the project has been amended)

### Preventing monolithic drift

As software decompositions grow companion analysis surfaces (context budget analyses, coverage telemetry), those surfaces SHOULD live in companion files rather than being embedded in the main decomposition document. Dependency views remain derived queries from local needs, rather than authoritative decomposition companions. The main document remains a concise control surface.

Any single-file review bundle, reporting dashboard, or publication render assembled from the modular package is a **derived publication artifact** and must be explicitly labeled as such. It must not silently become the authoritative amendment surface.

### Package-role labeling

All major decomposition outputs must declare their package role, using one of
four labels:

- the main decomposition document is the **working surface**
- any companion CSV/JSON files are **authoritative companion registers**
- an active scope-change amendment snapshot or historical checkpoint snapshot,
  where present, is a **snapshot / handoff artifact**
- any assembled review/publication bundles are **derived publication artifacts**

A companion register is authoritative for its machine-truth unless the package
explicitly documents otherwise.

---

## Validity

### Normative — "What must it be?"

This section defines requirements for a valid software development decomposition.

### Completeness requirements

A decomposition is complete when:

| Requirement | Validation |
|---|---|
| Scope defined | SSOW exists; each scope item has an ID and `IN|OUT|TBD` status |
| Objectives derived | Objectives list exists and is human-confirmed |
| Packages flat and domain-based | Package list exists; each package has a scope description that is a *work domain/category* (not a phase) |
| Package coverage | Every `ScopeItemID`, whether IN, OUT or TBD, is assigned to exactly one Package; only IN items map to Deliverables |
| Deliverables defined | Deliverables exist within each Package with IDs, types, responsibilities (TBD allowed) |
| Deliverable assignment | Every deliverable belongs to exactly one Package |
| Artifacts anticipated | Each deliverable lists anticipated artifacts (TBD allowed) |
| Scope Ledger present | Scope Ledger table exists with stable IDs and mappings |
| Coverage & Telemetry present | Summary metrics and open issue taxonomy exist |
| Vocabulary Map present | Canonical terms ↔ synonyms table exists |
| Context Budget QA present | Every deliverable has `ContextEnvelope`; `XL` items are split or explicitly accepted as open issues |
| Product structure stated | For a decomposition begun under this text: the Product Structure, Interface Register and Allocation sections exist in the full form or in a proportionate form the method allows, and say which; every Module has its fields; every Interface the method requires has one `DefinedBy` (`TBD` allowed and listed as an open issue); every Deliverable names the Modules it lands in, or `none`. A product of one Module still lists its public contracts and stored formats and omits only Allocation |
| Examination stated | For a decomposition begun under this text: the Examination and Integrated Path section exists; every deliverable has an expected examination or `TBD`; every objective has a check and a carrier, or `TBD`; the thin end-to-end path is named or stated absent; every `TBD`, and every deliverable with no inexpensive examination, is listed as an open issue |

### Consistency requirements

A decomposition is consistent when:

| Requirement | Validation |
|---|---|
| No scope overlaps | A scope item is not assigned to multiple packages |
| No scope gaps | No scope item, whether IN, OUT or TBD, remains unassigned to a package |
| Stable IDs | IDs do not change across revisions unless explicitly requested |
| Terminology consistent | Canonical terms are used consistently; synonyms are mapped |
| Decisions explicit | Non-trivial choices are recorded and referencable |
| Agent-executable deliverables | Deliverables are sized to be completed by a Type 2 specialist within bounded context; items that cannot be are flagged and gated |
| One steward | Every Module has exactly one steward Package (except under the pre-decomposition brownfield form in [product-structure.md](product-structure.md#proportion), where `TBD` is listed as an open issue until scope decomposition names product Packages); for an `external` Module it answers for the pinned revision only |
| One-way dependencies | The Modules can be listed so that each depends only on earlier ones; a cycle, or a present dependency against the order, is an open issue or a recorded departure |
| One definer and a builder | Every Interface has exactly one definer, and every Module not yet built, whether `proposed` or `accepted`, has at least one Deliverable that adds to it or changes it; defining one of its Interfaces does not build it. An `exists` or `external` Module that nothing lands in is an untouched dependency and no issue |
| Contended Modules treated | Every contended Module has a treatment the method allows, chosen at checkpoint group 2, unless the undertaking is declared worked one Deliverable at a time |
| One implementation | No two Modules have the same responsibility; a second implementation kept on purpose names its parity check and its end condition |
| Interfaces by provider | Every Interface is listed under one provider Module and names no consuming Deliverable |

### Package-role requirements

A decomposition declares its package roles when:

| Requirement | Validation |
|---|---|
| Package-role labeling | Every major output is labeled as working surface, authoritative companion register, snapshot / handoff artifact, or derived publication artifact |
| Companion inventory | The main decomposition document has a companion inventory section listing every companion register and its role |
| Authoritative surface declaration | The output states which surfaces are authoritative and which are derived |
| No unlabeled monolithic output | Any single-file render is labeled as a derived publication artifact |

### Anti-patterns (invalid outputs)

| Anti-pattern | Why it fails |
|---|---|
| Packages are phases (e.g., “Phase 1/2/3”) | Packages must be domain partitions, not a timeline layer |
| Deliverables are epic-sized capabilities | Deliverables are the smallest unit; downstream agents cannot safely execute them |
| Cross-domain “god deliverables” | Violates bounded-context intent; must be split across packages |
| Inventing scope items/objectives | Breaks grounding; corrupts downstream work |
| Nested packages | Breaks flat partition invariants |
| Silent ambiguity resolution | Hides defects; blocks later reconciliation |
| Missing scope ledger / telemetry | Prevents machine-checkable coverage and iteration quality |
| No stable IDs | Prevents tracking and comparison across revisions |
| Undeclared package roles | Downstream agents cannot tell authoritative surfaces from derived ones |
| The product structure as a Deliverable | It is what the Deliverables are allocated against; made a Deliverable, it can be deferred while the work it should have shaped goes ahead |
| A Module as a unit of work | Work is assigned by Deliverable; a Module assigned as work turns a capability into slices no one can examine end to end |
| A contended Module with no treatment | The Deliverables concerned write the same code and cannot be worked together |
| An Interface with two definers | Two Deliverables each build their own version of one contract |
| A forwarding wrapper as a Module | A part that only forwards within one process hides nothing; a part that carries calls across a process, runtime or trust boundary is a Module |
| Deliverable pairs in the Interface Register | It becomes a second dependency network beside the local needs |
| Deriving Packages from existing Modules or crates | Freezes today's code boundaries instead of testing them against scope; derive Packages from accepted product intent first, then assign stewards so disagreements surface as refactoring findings |
| Committing Order or Depth grids as maintained registers | The grids are transient diagnostic working aids for decomposition and refactoring, not kept repository artifacts |
| Monolithic main document embedding heavy companion truth | Inflates the working surface, makes narrow diffs harder and invites disagreement with the companion registers |

## Artifacts and schemas

Size examples and file-count ranges are planning calibration, not model capability limits. Judge semantic coupling, context sufficiency, and verification demands against the actual undertaking; record current run constraints in its brief.


### Descriptive — "What is it?"

This section defines the entities and required tables in the decomposition output.

### Required entities

#### Scope Item
- `ScopeItemID` (stable; e.g., `SOW-003`)
- `Statement` (atomic scope statement)
- `InOutStatus` (`IN|OUT|TBD`)
- `SourceRef` (best-effort; `TBD` allowed)
- `Notes`

#### Objective
- `ObjectiveID` (stable; e.g., `OBJ-001`)
- `Statement`
- `Notes`
- `MappedDeliverables` (best-effort; may be empty but must be flagged)

#### Package (Work Domain)
- `PackageID` (stable; `PKG-XX`)
- `Name`
- `ScopeDescription` (work category/domain; must not be a phase)
- `InclusionCriteria` (optional)
- `Exclusions` (optional)

#### Deliverable (Agent-executable unit)
Minimum fields:
- `DeliverableID` (stable; `DEL-XX-YY`)
- `Name`
- `ParentPackageID`
- `Description`
- `ResponsibleParty` (`TBD` allowed)
- `Type` (software-oriented deliverable type; see taxonomy below)
- `AnticipatedArtifacts` (list; `TBD` allowed)
- `CoversScopeItems` (best-effort)
- `SupportsObjectives` (best-effort)
- `ContextEnvelope` (`S|M|L|XL`) — REQUIRED for this agent
- `ContextEnvelopeNotes` (why it is sized as such; MUST be present when `L` or `XL`)

##### ContextEnvelope rubric (guidance; used in QA)
- `S` (Small): single subsystem; ≤ ~5 files touched; one primary change + tests/docs; minimal dependencies.
- `M` (Medium): single subsystem; ≤ ~15 files touched; one cohesive feature slice; clear acceptance tests.
- `L` (Large): still single package/domain, but may involve multiple components within that domain; SHOULD be split if possible.
- `XL` (Too large): cross-domain or broad refactor; MUST be split, or explicitly accepted as an exception at checkpoint group 2 and carried into the final audit.

"Subsystem" here means a Module. The envelope measures how much a Type 2
specialist must hold to do the work. It does not measure collision, which
Allocation reports: a capability that adds a part to several Modules through
their extension points is not thereby larger, and is not the cross-domain
"god deliverable" of the anti-patterns.

#### Module (part of the product)
- `ModuleID` (stable; `MOD-NN`)
- `Name`
- `Responsibility` (what it does for the product, in one sentence)
- `Hides` (what can change without the rest changing)
- `StewardPackageID` (exactly one, except `TBD` under the pre-decomposition brownfield form in [product-structure.md](product-structure.md#proportion) until scope decomposition names product Packages; for an `external` Module, the Package that answers for the pinned revision and for changing it)
- `DependsOn` (ModuleIDs; empty for a Module that depends on none)
- `Runtime` (the process or runtime it runs in, where the product has more than one)
- `Standing`: `proposed` (under preparation), `accepted` (accepted at checkpoint group 2, not yet built), `exists` (accepted and already part of the product), `external` (the product depends on it and another project owns it; its Interface is defined by the pinned revision or specification), or `retiring` (a Deliverable removes it)
- `HighConsequence` (`yes | no`, optional until the project adopts a diff-routed PR gate): Module-root approximation of the project's effect-based high-consequence classes, accepted by the human at checkpoint group 2; Interface rows still route cross-boundary files in a `no` Module
- `Locations` (its code locations, as coarse directory, package or crate roots — with optional `!` exclusions for unshipped test/build files — and never file by file; `TBD` until setup settles them)
- `Notes`

#### Interface (what a Module publishes)
- `InterfaceID` (stable; `IF-NN`)
- `ProviderModuleID` (exactly one)
- `Kind` (`in-process | process | stored format | command line | network | cross-repository | extension point`; a kind the list lacks is added in the Vocabulary Map)
- `Offers` (what a caller or reader gets)
- `MustHold` (what stays true across it)
- `DefinedBy` (exactly one definer: the DeliverableID that will define it, an existing schema, contract file or document, or an external specification or pinned revision; name the Deliverable wherever it is known, and keep `TBD` for what is really unknown)
- `ChangeRule`: `free` (the provider and its callers inside the product change together), `versioned` (it carries a version and earlier versions stay readable), `in step` (it follows an external specification or a named counterpart and changes only with it), `frozen` (it does not change once records depend on it), or `provisional` (a preliminary form in use under a hold, with the Deliverable that reconciles it named)
- `Standing` (`proposed | accepted | exists | retiring`, as for a Module; an Interface of an `external` Module is `exists`)
- `Notes` (where a project runs a diff-routed PR gate, may include `Routed with:` naming non-definer files that carry or check part of the Interface so the router covers them without making them definers)

#### Artifact (software-aware)
Artifacts are anticipated tangible outputs. They MAY be listed plainly or structured.

Optional structured artifact fields (only if useful):
- `ArtifactID` (optional)
- `Name`
- `ParentDeliverableID`
- `Type` (suggested software taxonomy: `CODE|TEST|DOC|CONFIG|MIGRATION|SCRIPT|OTHER`)
- `Notes`

Rules:
- Do not invent artifact details. If unknown, use `TBD`.

---

### Required sections / tables in the Decomposition Document

#### 1) Vocabulary Map (table)
Columns:
- `CanonicalTerm`
- `Synonyms`
- `Notes`

#### 2) SSOW (list or table)
Minimum: atomic scope items with IDs and `IN|OUT|TBD`.

#### 3) Packages (table or grouped sections)
Minimum: `PackageID`, `Name`, `ScopeDescription`, and inclusion/exclusion notes.

#### 4) Deliverables (tables grouped by Package)
Minimum: deliverable fields above + `ContextEnvelope`.

#### 5) Scope Ledger (table)
Minimum columns:
- `ScopeItemID`
- `InOutStatus`
- `ScopeItemStatement`
- `SourceRef`
- `PackageID` (exactly one for every item, whether IN, OUT or TBD)
- `DeliverableID(s)` (IN items: one or many, or `TBD`; blank for OUT and TBD items)
- `ObjectiveID(s)` (zero or many; or `TBD`)
- `DecisionRef` (optional)
- `OpenIssue` (`TRUE|FALSE`)
- `Notes`

Hard rule: every `ScopeItemID`, whether IN, OUT or TBD, has exactly one
`PackageID`. Only IN items require Deliverable mappings; an OUT or TBD item's
home is for accountability and traceability.

#### 6) Coverage & Telemetry (summary block)
Minimum fields:
- `ScopeItemCount`
- `PackageCount`
- `DeliverableCount`
- `ObjectiveCount`
- `UnassignedScopeItems` (scope items of any status without a Package; must be 0 for acceptance)
- `ScopeItemsWithoutDeliverableMapping` (IN items)
- `UnmappedObjectives`
- `ContextEnvelopeCounts` (S/M/L/XL)
- `ModuleCount` and `InterfaceCount`
- `ModulesWithoutSteward` and `InterfacesWithoutOneDefiner` (IDs; each must be empty for acceptance or be a listed open issue the human has decided)
- `ContendedModules` (each ModuleID with the Deliverables that make it contended, the count of Deliverables and of Packages that land in it, and its treatment)
- `ContendedModulesWithoutTreatment` (must be empty for acceptance; an accepted cost is a treatment)
- `OpenIssuesByType` (counts + IDs)
- `Revision` + date

#### 7) Open Issues list
List unresolved items referencing stable IDs.

#### 8) Decision Log / Change Log
Record non-trivial boundary or sizing decisions.

#### 9) Examination and Integrated Path
A section of the main document. It adds no register column and no companion
file. It is required of a decomposition begun under this text. An earlier
accepted decomposition remains valid without it, including when it is later
amended. Minimum content:

- per Deliverable: `DeliverableID`, the expected examination and what it would
  observe (`TBD` allowed), and whether that examination is inexpensive enough
  to run repeatedly while the work is under way;
- per Objective: `ObjectiveID`, its check, and the Deliverable or integration
  owner that carries it (a check may be shared, and may be the thin path;
  `TBD` allowed);
- the thin end-to-end path and its carrier, or one line stating that the
  undertaking has no integrated path;
- any coupled core: member `DeliverableID`s, the integration owner, the shared
  check, and why separate checks would not serve.

These entries describe intended examination. Setup draws on them when it
authors each Deliverable's verification entries (`scope-of-work` defines the
kinds). They are not acceptance criteria and establish no result. Do not
invent an examination or an Objective's check; an unknown one is `TBD` and an
open issue.

#### 10) Companion Inventory
List every companion register and other major output with its filename,
package role and a one-line description, so that a later agent can tell which
surfaces are authoritative and which are derived. `Companion_Inventory.csv`
may back this section. A package with no companion files says so in one line.

#### 11) Product Structure
A section of the main document, required of a decomposition begun under this
text. An earlier accepted decomposition remains valid without it, including
when it is later amended, and its project may add this section and the next
two by its own decision without a scope change. Minimum content: one row per
Module with the Module fields above, listed in dependency order, and one line
for each recorded departure from that order. A product of one Module states
that in one line and holds here what Allocation would have: the Deliverable
that builds the Module, where it is not yet built, and each treatment with
the Deliverables concerned, for contention in the Module itself and for any
shared thing outside it that many Deliverables edit. An undertaking declared
worked one Deliverable at a time states that here and omits treatments. A structure carried by reference names the accepted
structure it refers to, held in this repository, and lists only the Modules
this undertaking defines, changes or removes. The section says which
proportionate form was used and why.

#### 12) Interface Register
A section of the main document, required on the same terms. Minimum content:
one row per Interface with the Interface fields above, grouped under its
provider Module, for the Interfaces the method requires. It names no
consuming Deliverable.

#### 13) Allocation
A section of the main document, required on the same terms and omitted for a
product of one Module. Minimum content:

- per Deliverable: `DeliverableID` and the ModuleIDs its work lands in, or
  `none`, each marked `defines`, `adds`, `changes` or `removes`. Deliverables
  of one Package that only add to Modules that Package stewards may share one
  row;
- per contended Module, and per shared thing outside the product structure
  that many Deliverables edit: the Deliverables concerned and its treatment,
  or one line stating that the undertaking is worked one Deliverable at a
  time. An order may be declared in one list item or one table cell, with
  the word `order` and a colon ahead of whole DeliverableIDs joined by `>` or
  `->` (`MOD-03 order: DEL-04-03 > DEL-02-04`); the setup cross-check reads
  an order declared so against the needs setup authors, and warns where a
  declared element is not a whole DeliverableID. An order stated otherwise,
  or inside a blockquote, fenced code or a heading, is checked by reading.

Allocation says where work lands. It is not a dependency record: what a
Deliverable relies on is a need, authored at setup.

---

### Deliverable type taxonomy (software-oriented; suggestive, not mandatory)

Use these values (or project-specific equivalents) to keep deliverable types legible:

- `REQ_SLICE` — requirement/acceptance criteria slice
- `UX_UI_SLICE` — UI/UX component/view slice
- `API_CONTRACT` — endpoint/contract definition (OpenAPI/TS types/etc.)
- `BACKEND_FEATURE_SLICE` — backend behavior slice (single bounded feature)
- `DATA_MODEL_CHANGE` — schema/model change (with migration/rollback notes)
- `MIGRATION_SCRIPT` — migration job/one-off data movement tool
- `TEST_SUITE` — unit/integration/e2e test additions for a bounded behavior set
- `CI_CD_CHANGE` — pipeline/build/release config change
- `OBSERVABILITY` — logging/metrics/tracing additions for a bounded surface
- `SECURITY_CONTROL` — authn/authz, secrets, hardening, policy enforcement
- `DOC_UPDATE` — developer/user documentation update
- `CAPABILITY_SLICE` — one capability delivered end to end, landing in the Modules it needs
- `EXTENSION_POINT` — the Interface through which later Deliverables add to a Module without changing it

Rule: if the SOW explicitly requires a different type naming scheme, adopt it and record in the Vocabulary Map.
