# software-decomp — the product structure

Load this at group 2 preparation and at the handoff to setup. It says how to
propose the main document's
[Product Structure](contract.md#11-product-structure),
[Interface Register](contract.md#12-interface-register) and
[Allocation](contract.md#13-allocation) sections.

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
