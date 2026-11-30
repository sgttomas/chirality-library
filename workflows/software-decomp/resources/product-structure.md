# software-decomp — the product structure

Load this at group 2 preparation and at the handoff to setup. It says how to
propose the main document's
[Product Structure](contract.md#11-product-structure),
[Interface Register](contract.md#12-interface-register) and
[Allocation](contract.md#13-allocation) sections, and how to examine the
proposal before the checkpoint.

Packages and Deliverables divide the work. Modules divide the product. The
decomposition needs both, because several Deliverables that must write the
same code cannot be worked together, and only the product's structure shows
where that will happen. Settle the two against each other, and revise a
Package boundary where a Module would otherwise have two stewards. Where the
Packages are already accepted or a boundary cannot move, propose one steward
and list the Module as an open issue.

## What to propose

- **Modules.** Name the parts of the product. A Module hides something that
  can change without the rest changing: a design decision, such as how
  results are stored, or the carrying of calls across a process, runtime or
  trust boundary, such as a command registry or generated bindings. A part
  that only forwards within one process hides nothing and is not a Module.
  Use as few as the intent distinguishes: divide where what is hidden, the
  trust boundary or the runtime differs, and not to give a Deliverable a
  Module of its own. Give each Module one steward Package, which answers for
  what its Interfaces say must hold; the steward is not its only author. A
  part another project owns, such as an engine at a pinned revision, is
  listed as external: its steward Package answers for the pinned revision and
  for changing it, and not for the part's inside.
- **Dependency order.** State which Modules each depends on. Dependencies run
  one way, so that the Modules can be listed with each depending only on
  earlier ones, and the parts that hold the product's rules depend on nothing
  that presents, stores or transports them. For a product that exists, this
  is the order to reach: record a present dependency that runs against it as
  an open issue with the Deliverable that removes it, or as a departure the
  human accepts.
- **Interfaces.** List what each Module publishes, under its provider: every
  public contract and stored format the intent names, every boundary between
  processes, runtimes or repositories, every extension point, and any other
  contract that is versioned, kept in step with something outside, or frozen.
  What crosses a repository includes shipped assets, licences and a package's
  exports.
  An in-process call surface that changes freely needs a row only when it is
  contended or carries an invariant another Package relies on. Each Interface
  has exactly one definer: the Deliverable that will define it, an existing
  artifact, or an external specification. Name the Deliverable wherever it is
  known, and keep `TBD` for what is really unknown. Do not list which
  Deliverables use an Interface: a Deliverable's use of it is a need,
  authored at setup.
- **Allocation.** For each Deliverable, name the Modules its work lands in
  and how. A Deliverable lands in a Module when its product code is written
  there or when it defines one of that Module's Interfaces; using a Module is
  not landing in it. It **defines** an Interface; it **adds** a part of its
  own, in files only it writes; it **changes** an Interface already defined
  or code that other Deliverables also write; or it **removes** a part the
  product had. A registration that edits a file other Deliverables also edit
  is a change. A Deliverable whose work is not product code lands in none.
  A Deliverable remains a whole capability and may land in several Modules; a
  Module is never a unit of work.
- **Contended Modules.** A Module is contended when more than one Deliverable
  changes it or removes from it; when more than one Deliverable adds to it
  and it has no extension point for what they add; or when a Deliverable of a
  Package that does not steward it does anything to it other than add through
  an extension point. For each, propose a treatment:
  - an order in which the Deliverables concerned change it, one at a time.
    Prefer this where two or three Deliverables are concerned;
  - an extension point, recorded as an Interface and defined by a named
    Deliverable before the others add through it. Keep this for a Module that
    many Deliverables or several Packages land in: an extension point designed
    before its first real user is often the wrong one, and in some languages
    adding a part still means editing a shared file;
  - a provisional Interface: the Deliverables proceed against a stated
    preliminary form, with what is unsettled held and a named Deliverable
    that reconciles them once it is settled. Unlike a coupled core, each
    Deliverable can proceed and be examined separately against that form;
  - for a single change from outside the steward Package, its examination
    against what the Module's Interfaces say must hold, in the review the
    project already requires;
  - the cost, stated for the human to accept.

  Tests, build and CI configuration, documents and example data are outside
  the product structure unless the product ships them. Where many
  Deliverables will edit one such shared thing, such as a common fixture, a
  manifest or lockfile, or a register every change appends to, list it
  alongside the contended Modules
  in Allocation and give it a treatment in the same way.
- **Builders and one implementation.** Every Module not yet built, whether
  proposed or accepted, has at least one Deliverable that builds it: one that
  adds to it or changes it. Defining one of its Interfaces builds nothing. A
  Module with no such Deliverable, and an Interface with no single definer,
  is an open issue: the
  human names the builder, merges the definers or removes the part. Do not
  add a Deliverable to fill the gap. Each responsibility has one Module. A
  Deliverable that replaces an implementation removes what it replaces; a
  second implementation kept on purpose, such as a reference twin, is
  recorded with the check that holds the two together and the condition that
  ends it.

A Module or an Interface is a design proposal and not scope. It is marked
proposed until the human accepts it at group 2, it justifies no Scope Item,
and an unknown is `TBD` and an open issue.

## Proportion

Keep the structure in proportion to the undertaking, and say in the Product
Structure section which form was used and why.

- A product of one Module says so in one line, lists its public contracts and
  stored formats, and omits Allocation. Its Product Structure section then
  also holds what Allocation would have: the Deliverable that builds the
  Module, where it is not yet built, and each treatment with the Deliverables
  concerned, both for contention in the Module itself and for a shared thing
  outside it that many Deliverables will edit, such as a manifest or a
  fixture.
- Contention arises only where Deliverables are worked at once. Where the
  human states that the undertaking will be worked one Deliverable at a time,
  treatments are omitted and the decomposition says so; they are proposed
  before a second lane starts. Allocation is still written, so that what the
  decomposition expected can later be set beside what happened. Where the
  product is also one Module, both forms apply: Allocation is omitted and so,
  while the work stays one Deliverable at a time, are treatments.
- Where the product exists and its structure is already accepted, carry
  that structure by reference and list only the Modules and Interfaces this
  undertaking defines, changes or removes. In a repository begun as a copy of
  another, the structure referred to is the one carried in the copy, with the
  revision it was copied from recorded; the repository stands alone and does
  not point into its source.

## Examine the proposal before the checkpoint

The registers can be complete and consistent while the work cannot be done in
the order proposed, or while an Interface costs its users more than it hides
from them. The register validator sees neither. Before checkpoint group 2 the
proposal is examined for both, and revised.

**Who examines.** A reader that did not prepare the proposal finds what its
preparer cannot see in its own work. WORKING_ITEMS assigns both examinations,
as one bounded contribution, to a TASK that has not seen the preparation, and
gives it the draft, the accepted intent and, where the product exists, its
code, and no account of any of them. WORKING_ITEMS integrates what the reader
finds. For a small undertaking, such as one decided in a combined review
sitting, the preparer may make the examinations itself. Neither case is the
group 3 audit, which is unchanged.

**What comes of them.** The examinations change the proposal. They add no
section, register or record, and the grid below is a working aid that is not
kept. A finding is recorded only by correcting what the proposal already
holds: a Deliverable's expected examination, an Interface's fields, a
Module's `Hides` or `DependsOn`, Allocation and the shared things it lists, a
treatment, a coupled core, a recorded departure, an open issue, or a cost the
human accepts. They are finished when each finding that matters to the
decision has changed the proposal or become one of those.

**How far to look.** Where the product exists, look before judging, at the
boundaries the proposal changes: what other parts import from a part, how
many places name the same path, rule or stored thing, and what tests, build
scripts and generators reach into a part the proposal removes. Search and
sample; nothing here asks for an inventory. Where an account of the product's
observed structure was supplied at group 1, start from it.

The order examination is adapted from the design matrix of axiomatic design
(Nam Suh), which relates what a design must achieve to the parts that achieve
it; here it relates work to the parts it writes. The depth examination
follows David Parnas on hiding a decision and John Ousterhout on deep
modules.

### Order

Begin with each Deliverable's expected examination, in the Examination and
Integrated Path section, and ask what must exist and work for that
examination to be made. Each such thing is supplied by the product as it
stands or by a pinned external part, by the Deliverable itself, or by another
Deliverable. The last may be something that is not product code, such as a
fixture.

Take the order of work from what the proposal states: an explicit sequence,
its phase hints, the thin end-to-end path, and the order each treatment sets.
The most specific statement governs. Where the proposal states no order among
some Deliverables, ask only whether an order exists that satisfies the
questions below.

Where Allocation is written, a grid helps. List the Deliverables down the
side in that order, with the members of a coupled core as one row, and the
Modules across the top in dependency order. Mark each landing: light where
the Deliverable only adds through an extension point, and heavy otherwise,
which includes defining, changing, removing, and adding where there is no
extension point. Mark what a Deliverable writes, never what it uses. Where
Allocation is omitted or the structure is carried by reference, ask the same
questions of the Deliverables' descriptions and expected examinations.

- **Each examination can be made when its Deliverable finishes.** Whatever it
  needs from another Deliverable is supplied earlier, whether that
  Deliverable's landing is heavy or light. Where it is not, move the
  Deliverable or split off the part that can be examined now. Only
  Deliverables that are deciding a shared Interface together form a coupled
  core; one that merely comes too early is moved.
- **What an examination relied on is not then reshaped unnoticed.** Where a
  later Deliverable makes a heavy mark on a Module or Interface that an
  earlier examination relied on, say what shows the earlier result still
  holds.
- **Consequence follows dependency.** A heavy mark on a Module can change
  what every Module depending on it produces. Where a comparison or other
  check protects those results, each Deliverable that changes something they
  depend on carries it, or the integration owner does.
- **An Interface whose first use by another Deliverable comes later** is
  sound where its defining Deliverable's own examination can judge it.
  Otherwise define it with that first use, or make it provisional as the
  treatment above provides: the preliminary form, what is held, and the
  Deliverable that reconciles it.
- **What accepted scope will require every earlier Interface to carry.** Ask
  what a use already in the accepted scope will need each operation to state
  that the first ones built do not, such as which of several sets of results
  it reads or on whose behalf it acts. Settle it in the Interface that first
  carries it. Introduced later, it is an edit to everything built in between,
  and no landing in Allocation records it. This asks only about uses the
  accepted scope names.
- **What one more addition touches.** For each extension point the proposal
  relies on, say what a further addition writes: files of its own only, or
  also a shared file. For a Module not yet built, name the file its defining
  Deliverable will create. An edit to a shared file is a change, as
  Allocation defines, and is recorded as one. Where an extension point will
  have had one addition or none when others come to depend on it, and being
  wrong about it would be costly, have its defining Deliverable's examination
  make a second addition, a synthetic one where the real second is held.
- **Removal ahead of replacement.** Where a Deliverable removes a part and
  later Deliverables rebuild what it did, say what protects that behaviour
  until the last of them finishes, and check that nothing still reaches into
  what is removed.

Among the shared things Allocation lists, keep three kinds apart: what is
authored; what is generated, such as bindings and lockfiles, which is
regenerated by its generator and never merged by hand; and reference data
captured once, where capturing it again is a change to reference data.

### Depth

A Module's Interfaces are what it costs everything that uses it, and what it
hides is what it is worth. Read the Modules and the Interface Register for
the signs below. Most are answered by an Interface of a Module the proposal
already has, such as a reader for results or one declared list, and not by a
new Module.

- **One rule that several Interfaces each enforce.** Where the same thing
  must hold on the Interfaces of several Modules and each enforces it
  separately, the one that forgets fails without notice. Find one place that
  can hold it so that it cannot be skipped: a handle obtainable only through
  the check, a type that admits only the permitted case, or one list that the
  others read. The other Interfaces still promise it, and rely on that place
  to keep it.
- **One capability declared in every layer.** Where each Deliverable adds the
  same capability to several Modules in turn, such as an operation, a command
  that forwards to it and a tool that forwards to it, those layers only pass
  calls through. Declare the capability once, with which layers may serve it,
  and let each layer serve what it is permitted. A layer that adds something
  at a real boundary, such as authorisation or translation, is not passing
  through. This can remove the need for an extension point in each layer.
- **An Interface as wide as what it hides.** Count what a user must know to
  use it correctly, not what is visible. For a schema that replaces scattered
  conditions, count the distinct questions those conditions ask. For a result
  that several parts present, count the forms a presenter must handle. For a
  library, set the entry points a caller needs against what is public.
- **Several things hidden, and several Deliverables changing them.** Read
  down each column of the grid. Where several Deliverables make heavy marks
  on one Module and its `Hides` names more than one thing, ask whether they
  are changing the same thing. Where they are not, the rule for Modules
  applies: divide where what is hidden differs. Leave alone a Module that
  hides several things which nothing in this undertaking changes, or which
  its users reach through a small Interface.
- **A boundary crossed that the register omits.** Where one Module calls
  another in-process and the call carries something another Package relies
  on, [What to propose](#what-to-propose) gives it a row, whether the two
  Modules exist or are proposed. Check this for the existing Modules that a
  Module to be built will call, and for a dependency the code shows that
  `DependsOn` does not.
- **Stored things read by location.** For each stored thing, ask whether its
  layout is a contract the product means to publish, as with inputs that
  people edit and files exported for other tools, or a detail of the Module
  that writes it. A detail is read through that Module, so that where it is
  kept and how it is laid out can change.

## Handoff to setup

The three sections are structure the project keeps. They are not
Deliverables: no Deliverable has producing them as its output, and they
cannot be deferred as one. Setup:

- places them, in the form the decomposition states, in one file the
  project's agents read before choosing work, and
  records each Module's code locations as they are settled, as directory,
  package or crate roots and never file by file, so that the file is not
  itself edited by every change. That map from
  code to Modules is what keeps the structure true, and it lets the project
  set where Allocation said work would land beside the code paths each
  Deliverable comes to declare;
- turns each treatment into needs. A Deliverable that adds through an
  extension point declares its need of that extension point in its own
  `deliverable.yaml`; one that changes a Module after another declares its
  need of the earlier result; one that proceeds against a provisional
  Interface records the hold, and the Deliverable that reconciles it declares
  its need of the settled form. Allocation itself is no dependency record;
- carries stewardship into the project's review: the independent review the
  project already requires examines a change to a Module's Interface against
  what that Interface says must hold. This adds no reviewer and no gate;
- where the project's tooling allows, establishes a check that every location
  of product code belongs to one Module and that dependencies run in the
  accepted order, with the recorded departures excepted. A boundary a program
  checks holds under pressure; one stated only in prose is crossed without
  anyone noticing.

The project corrects the structure in the change that adds or splits a
Module. Moving a Module to another steward Package changes the accepted
decomposition and is handled as a scope change. Where the project's own rules
order changes that touch the same module, they mean a Module of this
structure, and the order they keep is the treatment's.

A project whose decomposition was accepted without these sections may add
them by its own decision. Adding them changes no Scope Item, Package or
Deliverable and is not a scope change; the human accepts them as at
checkpoint group 2. It keeps them in the same file at the same location as a
project that received them from setup, and names that file in its entry
instructions.
