# reverse-engineer-software — observed structure

Load this when examining an existing software project to recover its actual
structure, either for a bounded reference account or as supporting material
for `software-decomp` group 1.

**When to skip or bound.** Where the reference project already carries an
accepted `PRODUCT_STRUCTURE.md` that the successor expects to carry by
reference (such as a copied repository), skip the full map and deep reads and
run only two cheap mechanical checks at the accepted Module boundaries (noting
that one Module may span several build roots or occupy a directory within one
root): the file's `Locations` against the build-declared roots and directory
layout, and its `DependsOn` against the build dependency graph (and intra-root
imports where Modules share a root). Otherwise—when either check disagrees,
when the human asks, or when the successor does not expect to carry an
accepted `PRODUCT_STRUCTURE.md` by reference—run the map across the product
for a successor basis (and audit any existing `PRODUCT_STRUCTURE.md` in full);
for a bounded reference account, limit the map and reconciliation to the parts
inside the brief's bound and their edges to the rest, stating what was left
outside scope.

This account records what exists at one named revision. It is **not accepted
scope**, carries no `Standing` (which belongs to `software-decomp`), assigns
no successor `MOD-NN`, `IF-NN`, `PKG-XX` or `DEL-XX-YY` identifiers, and is
**not an accepted product structure** that a decomposition may carry by
reference. After acceptance, any carried copy stays unchanged at its named
commit SHA (and content hash when copied across repositories) as supporting
material and is never maintained beside `PRODUCT_STRUCTURE.md`.

## Four perspectives on observed structure

Use the four perspectives of
`docs/thesis/CHIRALITY_FRAMEWORK.md#32-the-four-perspectives` as
non-authoritative inquiry lenses over the same product-structure vocabulary
`software-decomp` uses. They correct one another and are not a fixed sequence;
organise the account by the sections below, not by perspective.

| Perspective | Ask backward | Forward counterpart |
| --- | --- | --- |
| **Ontology** | What parts, cross-boundary wiring, runtimes, trust boundaries, external dependencies and published interfaces actually exist? | `software-decomp` group 2 `Modules`, `Interfaces`, `Locations` and `DependsOn`. |
| **Epistemology** | What warrants each structural claim, and where do code, execution, tests, docs or a prior `PRODUCT_STRUCTURE.md` disagree? | Grounded `SourceRef` signals, `MustHold` invariants and open issues. |
| **Praxeology** | How do connected activities travel through the parts, and how did past building work actually land across them? | Vertical `Deliverables`, thin end-to-end path, `Allocation` and contended treatments. |
| **Axiology** | What in the observed structure earned its keep, what caused drag or collision, and what should carry, adapt, retire or serve as a reference twin? | Human rulings at checkpoints A and B (PRD constraints) and `software-decomp` group 2 (accepted structure, costs and departures). |

## Mechanical map

Keep inspection proportionate (`WORKFLOW.md`: do not scan the whole repository
by default) by capturing mechanical facts first, at **build-declared
granularity** (workspace members, crates, packages, apps, processes or
services). Call them **parts**, not Modules, and do not subdivide the map. When
only a running product is available without source code, record the externally
observable surfaces and state the unavailable build, import and history checks
as coverage gaps.

At the named reference revision, within the selected scope, record:

- **Build-declared parts and locations:** directory, package or crate roots;
  runtimes and processes; trust boundaries; and external parts owned by other
  projects with their pinned revisions or specifications. Where several
  lockfiles or ecosystems pin the same external part (for example Cargo and
  npm), note whether they must move in lockstep.
- **Dependency graph and cheap intra-root import scan:** what each part
  depends on (noting what the build tool enforces and what it does not), plus
  for any multi-module build root a lightweight module- or directory-level
  internal import scan (without reading function bodies) so internal cycles,
  rule-to-edge imports and uncoupled islands are visible before deep reads.
- **Enumerated entry points and boundary surfaces:** mechanically enumerate
  product-facing and externally observable surfaces at logical-group
  granularity (for example a bundled font family and its licence rather than
  every font file; runtime config or environment variables read by product
  code rather than build-tool defaults). Cover CLI commands, inbound and
  outbound IPC/RPC handlers, supplier-initiated requests and subprocess
  lifecycle hooks, push event streams, cross-runtime codegen seams, network
  endpoints, OS/host capability grants, CSP and platform permissions,
  build-time staging or compile-time env hooks, stored formats and migrations,
  shipped assets, package `exports`, and central registration points.
  Reconcile **one by one** against connected activities every surface that is
  a contract to someone outside the code (CLI, network, stored formats, host
  capabilities, outbound supplier or subprocess contracts); internal handlers,
  config keys and registration entries may be reconciled or set aside **by
  class with a reason**.
- **Commit co-change and contention history:** where Git or PR history is
  available, count by merged pull request where they exist and by commit
  otherwise, over a bounded recent window where history is long (stating the
  window and what preceded it). Report co-change per part and name the hottest
  files or directories—both product code (command registries, generated
  bindings, wiring spines) and non-product shared files (common test fixtures,
  manifests, lockfiles, append-only registers)—set against any prior
  deliverable or package boundaries. State limits when history is squashed,
  shallow, windowed or copied. File-level citations stay in this account and
  do not travel into `software-decomp`'s `Locations`.

## Selective findings

Read inside a build-declared root only when an observable trigger fires:

- an import running from rules code to storage, transport or presentation;
- the few files or directories that the most changes touch, or a co-change
  cluster moving apart from the rest of its root;
- a root large enough that its build-declared boundary describes little
  (including a single-package product);
- a process, runtime or trust boundary crossed inside one root; or
- a question the human is actively deciding (such as carrying versus rewriting
  a subsystem).

Record each finding at a directory-level path—inside one root or **spanning
several roots** (for example a command registry, generated bindings and
frontend client forming one wiring spine)—citing the command, build file or
code location that warrants it, and stating plainly when a claim is inferred.
Give findings no `MOD-NN` or `IF-NN` identifiers and no second parts table.

Examine observed parts and interfaces by reading the Module and Interface
fields defined in `workflows/software-decomp/resources/contract.md` backward,
holding every answer as a candidate with its warrant:

- **Hidden decision or boundary (`Hides`):** what each part actually shields
  (a design decision, or carrying calls across a process, runtime or trust
  boundary) versus intra-process forwarding wrappers.
- **Actual dependency direction (`DependsOn`):** cycles, rules code depending
  on presentation or storage types, and types duplicated by hand across a
  runtime boundary.
- **Published interfaces (`Kind`, `Offers`, `MustHold`, `ChangeRule`):** what
  actually holds in code and execution versus what documentation claims, and
  how each contract behaves in practice (`provisional` is a `software-decomp`
  group-2 treatment, not an observed state).
- **Duplicate implementations and legacy twins:** where two implementations of
  one responsibility exist (whether deliberate twins or accidental legacy
  duplicates), what check (if any) holds them together and whether any ending
  condition is recorded or met.
- **Contended surfaces:** product-code collision surfaces (including central
  registration files edited by many capabilities) and contended non-product
  files (shared fixtures, manifests, registers).

## Data in the wild, reference twins and prior structure files

- **Data held by users:** identify which stored-format versions, migrations or
  exported files users or downstream workflows actually hold outside the
  repository. Data outlives code; compatibility obligations belong in the
  accepted PRD as explicit constraints or exclusions.
- **Reference twin:** where a successor rewrite intends to verify against the
  reference product (per
  `workflows/software-decomp/resources/product-structure.md`), record the
  reference revision, the captured fixtures or datasets (cleared for the
  successor's repository or located for the reviewer) and the reproduction
  rule (including relevant dependency versions) so `software-decomp` group 2
  can record the parity check and its ending condition. Where the reference is
  someone else's product or licensed software, the human rules on what derived
  results or fixtures may be captured or kept before any are recorded.
- **Existing `PRODUCT_STRUCTURE.md`:** if the reference project already carries
  an accepted `PRODUCT_STRUCTURE.md` (or decomposition product structure),
  follow *When to skip or bound* above—running a full audit against the
  observed code and co-change history only when the file is not expected to be
  carried by reference, when the mechanical `Locations` or `DependsOn` check at
  the accepted Module boundaries disagrees, or when the human asks. Cite its
  existing `MOD-NN` or `IF-NN` identifiers only to report drift, missing
  locations or violated dependency rules as **findings**. Correcting the file
  belongs to the reference project; deciding whether the successor's
  decomposition carries that structure by reference or proposes a fresh Module
  structure belongs to `software-decomp` group 2.

## Handoff

Keep recovery uniform; do not force an upfront rewrite-versus-evolve switch at
framing, since real undertakings are often mixed per part.

- **Location and confidentiality:** keep the observed-structure account in the
  reference account, separate from the normative PRD. Where the successor lives
  in a separate repository, that repository stands alone: copy only material
  cleared for its confidentiality into the successor repository, bound by
  successor-local path, commit SHA in the successor repository, content hash
  and cleared reference revision, and never leave a path pointing back into a
  reference repository. Material that cannot travel stays outside the successor
  repository in a private reviewer channel, and its omission is recorded in
  publishable terms as an evidence gap in the pull request handoff.
- **What binds vs. what advises:** a structural lesson, boundary constraint,
  compatibility obligation or external-dependency rule binds the successor
  **only when written into the accepted PRD** and accepted by the human.
- **Recommendations and their consumers:** for items surfaced by the triggers
  above or constrained by the PRD, hand over the evidence and a labelled
  recommendation (carry as-is, replace, retire or keep as a reference twin,
  with its reason). These recommendations inform human rulings at checkpoints
  A and B (where any adopted constraint enters the PRD) and `software-decomp`
  group 2 (which proposes `Standing` and `Modules` with no obligation to
  preserve old part boundaries one-to-one).
- **Handoff pointer:** where a cleared standalone copy sits in the
  successor repository, name it in the pull request handoff and the
  decomposition brief (by successor-local path, commit SHA in the successor
  repository, and cleared reference revision, plus content hash when copied
  across repositories) so `software-decomp` group 1 can record structure
  signals from it by `SourceRef` without re-excavating the repository. Where no
  cleared copy can travel into the successor repository, record the resulting
  evidence gap in publishable terms in the pull request handoff and supply the
  restricted source locator outside the repository through a private reviewer
  channel (never as a path inside the successor repository or public pull
  request).
