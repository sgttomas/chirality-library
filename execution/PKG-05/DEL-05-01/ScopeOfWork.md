---
schema: chirality-deliverable-sow/v1
deliverable_id: DEL-05-01
package_id: PKG-05
decomposition_basis: execution/_Decomposition/PROJECT_DECOMP.md
project_scope_refs: [SOW-0009, SOW-0019, SOW-0020, SOW-0022, SOW-0023, SOW-0024, SOW-0025, SOW-0026, SOW-0044, SOW-0067, SOW-0081, SOW-0082, SOW-0086]
package_objective_refs: [OBJ-001, OBJ-002, OBJ-003, OBJ-005, OBJ-007, OBJ-008]
---

# Independent reuse and publication

## Purpose and Objective Traceability

Someone outside the Library can take an identified edition of it, or a single
role, skill, definition or tool, use it in their own project with everything it
needs, know exactly which source they hold, see what a later edition changes,
and decide for themselves whether to adopt it. The owner can publish an edition
whose source, contents and limits are known, and whatever a consumer pinned
earlier stays recoverable.

The [allocation](../../_Decomposition/PROJECT_DECOMP.md#examination-and-integrated-path)
places the examination of OBJ-005 here. [PRD](../../../docs/PRD.md)
LIB-03, LIB-04 and LIB-08 to LIB-13 govern the uses below, including V1,
V2, V5 and V6. O, R, A and numbered PRD citations retain their
[predecessor meanings](../../../docs/PRD.md#7-passage-to-the-successor),
including O5 with O2 and O3, A6 and A7.

| Scope items | Contribution | Objectives |
|---|---|---|
| SOW-0009, SOW-0019, SOW-0024 | Independent selection, tool guidance, copying with resources, notices and source identity | OBJ-001, OBJ-002, OBJ-005, OBJ-007 |
| SOW-0020 | Exercise affected interfaces at each change and qualify selected claims | OBJ-005 |
| SOW-0022, SOW-0067 | Prepare identified editions and preserve rendering, publication and shared uses through withdrawal | OBJ-002, OBJ-005 |
| SOW-0023, SOW-0044 | Explain migration, inspect changes and let a consumer keep a deliberate variation under LIB-15, V8 and Q5 | OBJ-005, OBJ-008 |
| SOW-0025, SOW-0026 | Protect private evidence and keep historical sources, earlier editions and consumer pins recoverable | OBJ-003, OBJ-005 |

[SOW-0081](../../_Decomposition/ScopeLedger.csv) serves OBJ-002 and OBJ-007.
Under SOW-0082 and SOW-0086 a recipient can try a variation privately,
compare what changed and return to the earlier choice. Apply LIB-15,
LIB-16 and the V8 and V9 receiving cases.

## Deliverable Definition — Ontology

An **edition** is a named publication of the Library: `Chirality library
<version>`, tagged `library-v<version>`, published by the owner from one exact
integrated source revision through the repository's release facility. Its
release carries the complete tracked-source archive of that revision, the
archive's SHA-256 checksum, the change account and the known limitations. It
is a source edition: its files are read and its tools run in place. It is not
an installed product, a Python package or an application runtime, and the
edition name of a book or manual is not a Library version.

A **publication candidate** is the concrete material proposed as an edition:
an identified source revision in its delivery form, with a proposed name. A
version proposal, a merge or a Git log is not a candidate.

Five words describe different acts, and none implies the next. A change or
candidate is **proposed**. A change is **integrated** when it is merged to
`main`. An edition is **published** when the owner releases it. Material is
**examined** when someone compares it with a basis. It is **adopted** when a
consumer changes its selected basis to it.

A consumer's **selected basis** is the edition or full source revision that
actually governs its use. Published editions are the consumer default;
following `main` is an explicit choice to use development.

A **local adaptation** is a consumer's changed copy of Library material,
marked so that it stays distinguishable from its source. A **derivation** is a
project document adapted from a Library source file. It may record that source
and the published edition it was last reconciled against in the optional
`metadata.upstream` field that `docs/document-metadata.md` defines.
For an Agent Skill keep the source and prior reconciliation distinguishable
under the selected format. A nested object cannot stand in for a string
in skill metadata. Q5 governs the representation. A private variation,
a proposed replacement and the version actually adopted have separate
identities.

A **named compatibility claim** says that a stated interface of a named
consumer works with stated Library material. It holds only for that consumer,
interface and use, the consumer's maintained contract or fixtures, and the two
revisions examined.

A **change account** explains, for an edition or an integrated change, the
holdings affected, the old and new basis, the reason, the difference in
meaning or use, and the known migration consequences. An edition's account is
in its release notes; an integrated change's account is its pull request
description.

A **recovery route** is a documented way to reach commit-pinned history, an
earlier edition or a removed holding. It names the repository, the tag or
revision, and whether that repository is public.

**Public material** is whatever this repository or a release carries.
Evidence drawn from a consumer's private operation is **cleared** when its
custodian has released it for publication.

- **OUT-001** — The consumer guidance: choosing a version, choosing and obtaining material, copying it with its resources and notices, marking adaptations, hearing of a new edition, and what a copy does not carry with it. Its homes are those in CLM-001. Explain private inspection, refusal and return to the earlier version without installing a workflow. Serves SOW-0009, SOW-0019, SOW-0024 and SOW-0025.
- **OUT-002** — The change-specific comparison required by REQ-002 for every affected named interface and, when selected under CLM-005, qualification of a release claim. Each reports the consumer revision, Library bytes, observations and limits. Include each affected method representation and the actual reader of its resources, including earlier retained callers. Serves SOW-0020 and SOW-0025. The one observed result recorded, for the claim CLM-005 records as withdrawn, is in the [consumer basis](https://github.com/sgttomas/chirality-library/blob/1d536c58b787db14d544783667e0fbe4d8c44cbd/execution/PKG-05/DEL-05-01/Work/ConsumerBasis.md#named-reader-examination-and-reproduction) under "Named-reader examination and reproduction", at revision `1d536c58b787db14d544783667e0fbe4d8c44cbd`; the file is no longer in the tree. That result is for the package bytes it examined. Its probe, `tools/workflow_runtime/fixtures/app_workflow_reader.rs`, was removed with the claim and is recoverable from this repository at revision `5ae5a126872ed72af8a63d20b6369b98788e3ff8`.
- **OUT-003** — For each edition proposed to the owner, a publication candidate: the proposed name and tag, the exact source revision, the complete tracked-source archive and its checksum, the notices, dependencies and known limitations, and, where the candidate changes a rendered reading edition, that edition regenerated from its committed source by `docs/alignment-manual/render_manual.py`. For SOW-0086 distribute definitions outside loaders and preserve independent use of the skills. Serves SOW-0022, SOW-0025, SOW-0067 and SOW-0086.
- **OUT-004** — The change account of each candidate against the prior edition; the update-inspection procedure in `README.md`; the comparison method for derivations, `workflows/compare-library-derivations/WORKFLOW.md`; and the inspection procedure exercised on the candidate against its prior basis. Include the skill for comparing a local derivation and the interpretation of the optional IF-30 result (SOW-0082). Supply a permitted adaptation and its expected differences for the software comparison. Serves SOW-0023, SOW-0025, SOW-0044, SOW-0081 and SOW-0082.
- **OUT-005** — The recovery routes of CLM-004, each documented in the guide that refers to what it recovers or, for the pre-library transition, in the private repository's recovery note. Serves SOW-0026.

Homes and boundary:

- **CLM-001** — The guidance lives in existing guides, and in a shared file this deliverable's part is the passage named here. In `README.md`: within "Use the library", choosing a version, obtaining and copying, staying informed and deciding whether to update, with the optional command-line details, and the licence statement; which holding to start from, and the rest of the file, are navigation. `LICENSE.md` is the repository notice. In `workflows/README.md`: the passage on copying a complete package and the passage on reading private-archive citations. In `docs/alignment-manual/README.md`: "Read and render" and the statements of where retired and earlier editions are recovered; how each book is presented, what standing it has, and the difference between a discovery link and the edition a claim relies on are navigation. This scope covers `workflows/compare-library-derivations/`, the manual renderer with its pinned requirements and rendering checks (MOD-12, IF-20), the archive builder and separate readiness helper in `tools/release/` (MOD-13, IF-21 for the archive), their guides and tests, and the consumer probes.
- **CLM-002** — `DEL-01-01` owns navigation and holding standing. `DEL-02-01` owns maintenance, review, integration, custody, retirement rules and metadata authorship. `DEL-02-02` owns the shared-reference repair. `DEL-03-01` owns locality tools, `DEL-03-02` former evaluator recovery, `DEL-03-03` metadata checks and selection, `DEL-03-04` verification and disclosure controls, and `DEL-03-05` withdrawal. `DEL-04-01` owns change reconciliation and locality examination, `DEL-04-02` reflection, decomposition and book content, `DEL-05-03` the earlier reduction and `DEL-06-03` the project-entry template. `DEL-03-03` supplies the comparison operation, `DEL-03-06` the optional definition, `DEL-05-04` the combined skill transition and `DEL-06-04` the practice trials. Each tool maintainer owns its guide and any adapter within that tool. Consumer adapters stay with their owners.
- **CLM-003** — Publishing an edition is the owner's act. A consumer's data, adaptations, adoption and product release are that consumer's. Private evidence stays with its custodian until cleared. Scheduling, external delivery and unattended operation belong to the operator who configures them. The shared Library checkout that App v4's and SWBPIPE's standing instructions name is moved only on an explicit coordinator request or the owner's direction; a Library development checkout and other consumers are not so restricted.
- **CLM-004** — The recovery routes are these. The pre-library execution transition is the tag `archive/pre-library-execution-2026-10-31` at commit `f80f1510fb50799764720303b86c36da64b75d19` in the private `sgttomas/chirality` repository, whose `projects/FROZEN.md` describes that transition and the recovery of the frozen products. Holdings removed from this repository in its migration are in that repository's Git history at or before `05d96f3e11`. Original consumer pins, including the App's historical SWBPIPE source identity and the manual editions the App's original project definition named, resolve in that history, and the manual index says where each retired or earlier edition is. Editions from `library-v2.0.0` are tags and releases of this repository; earlier editions were released from the private repository.
- **CLM-005** — No named compatibility claim is selected now. The claim previously selected, that chirality-app's workflow-package reader at revision `366e7a6656d807142e7bdeda0ccf99c37d7227b1` captures the Library's `coordinated-knowledge-work` package with each file's bytes and the package's content identity preserved and reads its declaration standing, was withdrawn on 2026-11-29 when that package was retired and the consumer no longer maintained that reader. A claim against another consumer, interface or revision is a new claim the owner selects, with its own contract and examination.

Outside the product: a packaging system, a notice register, a subscriber
registry, a separate edition or history record, a companion or service, any
consumer's adoption work, and the release act itself.

## Completion and Reliance Basis — Epistemology

- **REQ-001** — The guidance gives independent routes to consult, invoke or copy selected material through ordinary files, Git, archives and documented interfaces. Reading needs no Git installation, and each tool's real dependencies are stated in that tool's guide. For the material selected, the guidance identifies the edition or full source revision, the resources the material needs, the applicable licence notices and the known limitations, and tells the consumer to keep original relative paths, record the selected basis and mark local adaptations. The guidance directs a consumer to a published edition by default and presents following `main` as an explicit choice to use development. Ordinary use requires no sibling checkout, dated run directory, private input, credential, host application or online service. Tool guides give prerequisites, invocation, effects, outputs, failure behaviour, limits and recovery, including what to do when a resource is missing. The guidance says that a copy carries no authority: the Library's `AGENTS.md`, grants and execution rules govern work on the Library only. Keep the skill usable without the workflow runtime and retain an explicit path back to the prior selection. Source: PRD R13, R15, R17, §2.3; SOW-0019, SOW-0022, SOW-0025.
- **REQ-002** — Whenever a change affects a named consumer's interface or material it reads, exercise that consumer's maintained reader or fixtures at an identified revision against the exact Library candidate, even without a selected release claim. Apply the same test to each selected claim. A generic demonstration or a Library component test does not establish it. The claim stands only for the bytes examined, and is examined again when a change affects the material that interface consumes. The probe runs in a disposable complete export of the consumer, changes nothing in the consumer's reader, resources, pins or repository, and is not part of ordinary Library use or the Library's CI. If compatibility is unresolved or broken, hold the affected change until a supported path or coordinated adapter exists under the relevant authority. Continue unaffected work. Cover the representation trial before navigation changes and the final assembled inputs, including later edits to resources, paths and defaults. Distinguish a refusal at an edition pin from the reader’s treatment of an accepted input. Source: LIB-10, V6, earlier R13 and A6, SOW-0020.
- **REQ-003** — A candidate identifies its proposed edition name and tag, its exact source revision and its delivery form. The archive is built from the integrated Git objects of that revision, not from working files; every archived file's bytes and mode match that revision, and the checksum offered is the archive's. The candidate keeps the resources its material needs, the licence notices, the stated dependencies and the known limitations. A rendered reading edition it carries is the render route's output for an identified committed Markdown source and shows the source revision it was rendered from. Earlier editions and commit-pinned history stay reachable by their recovery routes. A merge is not a publication, and preparing a candidate publishes nothing. Preserve links and modes through extraction, self-contained reading editions and their resources, including unaffected editions. Retain shared publication operations until each last use is reconciled under Q2. Receipt, inspection and extraction must remain outside workflow loaders and watched locations. Enabling evaluation requires the adopting project’s authority on a specific host. Source: LIB-08, LIB-10, V6, earlier R15 and A7, SOW-0022 and SOW-0067.
- **REQ-004** — The change account names the affected holdings, the old and new basis, the reason, the difference in meaning or use and the known migration consequences; a list of commits is not an account. The inspection procedure uses existing release and diff facilities, leaves the consumer's interests and last examined basis with the consumer, and distinguishes the basis in use from the editions examined. A failed or partial inspection states its limit: a failed query is not absence, a failed comparison is not "no change", and a path-limited comparison says nothing about other material. Inspecting adopts nothing. Hearing of a new edition uses the hosting service's own watch and feed facilities. Distinguish earlier readable workflow selections, their skill counterparts and any executable definition. State what can still be declined and recovered. Source: PRD R16, A7; SOW-0023.
- **REQ-005** — Each recovery route names its repository, its tag or revision and whether that repository is public. Historical bytes are verified at their identified source before they are relied on, and what was not examined or cannot be reached is said. Original consumer pins keep their meaning; no route rewrites history. Recovery reinstates no earlier commitment, lifecycle state, structure or frozen development. Source: PRD R12, R15, §6.3 step 2; SOW-0026.
- **REQ-006** — Guidance, candidate material, release notes and any evidence published with them pass the maintained credential check at the basis examined. A fixture or summary drawn from a consumer's private operation is public only when cleared; private operational data stays with its custodian. Source: PRD R17; SOW-0025.
- **REQ-007** — The outputs shall perform no act owned by another deliverable as allocated in CLM-002. Leave navigation and standing to `DEL-01-01`, maintenance and metadata authorship to `DEL-02-01`, the shared-reference repair to `DEL-02-02`, locality tools to `DEL-03-01`, former evaluator history to `DEL-03-02`, selection and metadata checks to `DEL-03-03`, verification controls to `DEL-03-04`, withdrawal to `DEL-03-05`, change reconciliation and locality examination to `DEL-04-01`, reflection, decomposition and book content to `DEL-04-02`, the reduction to `DEL-05-03`, skill transition integration to `DEL-05-04`, method comparison software to `DEL-03-03`, the definition to `DEL-03-06`, practice trials to `DEL-06-04`, the entry template to `DEL-06-03` and other tools' guidance and adapters to their maintainers. Linking to a sibling's product, or applying it, takes nothing over.
- **REQ-008** — No output declares or implies an owner release, a consumer's adoption or product acceptance. None configures scheduling, external delivery or unattended operation. None creates a notice register, subscriber registry or separate edition history. Source: CLM-003; PRD R15, R16, §2.3.
- **REQ-009** — The comparison method for derivations is used when a consumer adopts an edition or explicitly selects a comparison, by that project's Agent 0 or a coordinator under that project's authority; the project's Agent 0 makes and integrates the edits. It compares the prior Library source, the project's adaptation and the target Library source together; without a prior baseline it compares adaptation with target and says that the history of each difference is unavailable. Deliberate local adaptations may remain. Add or advance a reconciliation reference only after checking the actual source and reconciling the complete adaptation against the published edition recorded. Leave it unchanged after a partial comparison. Use the optional `metadata.upstream` object only for documents whose format supports it. For an Agent Skill use only a Q5-supported form consistent with string metadata. Withhold recording when the source or supported form is unsettled. An improvement worth sharing goes to the Library's Agent 0 as a proposal. The method gives no authority to write in another project and requires no report, new checker or comparison at session start. Let the practitioner use IF-30 or the instructions alone. Explain resource and effective policy differences, absent provenance and limits on attribution. Comparing a variation never advances the recorded adoption. Source: PRD R13, R16.

- **AC-001** — Following only the guidance, from an identified edition, a reader who did not write it obtains the edition and one selected holding without Git, finds the holding's required resources and its licence notice, and can state the source basis of what they hold. The obtained bytes equal the stated revision's, and a copied workflow package keeps its relative paths and resources. Each tool the guidance points to states its dependencies in its own guide. The guidance sends the reader to a published edition by default and names following `main` as an explicit development choice. No step needs a sibling checkout, dated run directory, private input or credential. A recipient can inspect the material privately, choose a skill without its runtime counterpart and return to the earlier edition. Verified by VER-001. This is the obtaining part of PRD A6.
- **AC-002** — No named compatibility claim is selected now (CLM-005), so this criterion is not exercised now, and a claim the owner selects later states its own contract and checks. For the claim CLM-005 records as withdrawn, the criterion was that the consumer's own reader at the stated consumer revision captures the stated Library package: every captured file's bytes equal the package's; the content identity the consumer's contract defines is unchanged when the package is relocated and changes when one resource's bytes change; the declaration standing is read as that contract defines it for a package carrying no declaration, with no declaration or hygiene finding; and the original package and the consumer's reader source are unchanged afterwards, with the result naming both revisions. For any selected claim, no change that is incompatible with the named consumer's use of the covered material through the selected interface is integrated until a supported path or coordinated adapter exists for that consumer; while none exists the change is held, and a probe result that shows the incompatibility is reported as a failure. Verified by VER-002. This is the named-compatibility part of PRD A6.
- **AC-003** — For the candidate: it has a proposed edition name and tag; its archive identifies the stated revision, and the archive's paths, bytes and modes equal that revision's tracked tree with nothing added; the checksum offered equals the archive's SHA-256; the licence notice and the required resources of the holdings the guidance offers are in the archive; dependencies and known limitations are stated; each rendered reading edition the candidate changes equals the render route's output for its stated source; and no text calls the candidate published before the owner publishes it. Receiving, extracting or inspecting the candidate leaves definitions, triggers and starts unchanged. State what is unverified where the host cannot be observed. Verified by VER-003. Contributes to PRD A7.
- **AC-004** — The candidate's change account, read against the actual difference between the prior edition and the candidate, names each affected holding a consumer may have selected, its old and new basis, the reason, what changes in meaning or use and what a consumer must do or will lose, and separates known consequences from unknown ones. The recipient can identify which earlier uses retain support, which need an adapter or remain held and which edition a conclusion covers. Verified by VER-004. Contributes to PRD A7.
- **AC-005** — The update-inspection procedure, followed on the candidate against the identified prior basis with the release and diff facilities it names, yields the comparison. The exercise distinguishes the basis in use from the material examined and leaves the selected basis unchanged. A comparison against an unavailable revision is reported as failed, not as no change. A declined update leaves the earlier source and local variations intact. A comparison of no selected files cannot count as agreement. Verified by VER-005. Required for PRD A7.
- **AC-006** — Each route in CLM-004 is documented where OUT-005 places it, names its repository, tag or revision and whether it is public, and resolves when followed by someone with access. Historical bytes relied on equal the object at that source. What cannot be reached or was not examined is said, and no route restores earlier work. Verified by VER-006.
- **AC-007** — The public material of OUT-001 to OUT-005 at the examined basis passes the credential check, any published fixture or summary drawn from a consumer's operation is cleared, and the stated coverage of the screening is accurate. Verified by VER-007.
- **AC-008** — The outputs contain nothing CLM-002 allocates to a sibling as this deliverable's own, leave each act in CLM-003 with its owner, declare or imply no release, adoption or product acceptance, and add no notice register, subscriber registry or separate edition history. Verified by VER-008.
- **AC-009** — From the comparison method's text, a project's Agent 0 holding an adapted document, its Library source and a target edition can map the document to its source, compare the three or, lacking a prior baseline, the two while saying what is then unknown, settle each consequential difference as kept, changed locally, proposed upstream or unresolved, and tell whether the document permits adding or advancing `metadata.upstream`. For an adapted Agent Skill the reader can identify the approved Q5 form or leave the record unchanged. No nested object is written into skill metadata. Nothing in the method writes in another project or requires a report, a new checker or a comparison at session start. When using the optional comparison, the reader can identify which differences are observable, which remain unexplained and whether recorded reconciliation is justified. Verified by VER-009.

- **REQ-010** — Supply each method in OUT-004 as an independently selectable Agent Skill from one maintained source. Preserve its decisions, examples, identity, supporting resources, verifiable prerequisites and effective limits under [LIB-14 and LIB-15](../../../docs/PRD.md#lib-14--find-and-develop-a-method).
- **AC-010** — The recipient can identify when to use each skill, its contribution, participants, enforceable limits, decisions left to them, evidence of prior use and related expressions. The recipient can decline registration and adoption, keep a local exception and distinguish unexamined material from an unchanged result. Identify lost uses and withhold reliance on an unsafe selection. A successful format check alone is insufficient.

## Production and Verification Method — Praxeology

Choices that define the product:

- Ordinary facilities carry everything: files, Git, archives, the repository's
  releases and its comparison view. Nothing bespoke is added for a need they
  meet.
- Guidance lives in the existing guides named in CLM-001. There is no separate
  consumer manual.
- An edition's change account is its release notes, assembled from the pull
  requests integrated since the prior edition. The result of an examination is
  reported in the pull request that carries it and, where a consumer relies on
  it, in the release notes. The repository keeps no second record of either.
- A candidate's archive is taken from the integrated revision's Git objects
  after integration; a later revision needs its own archive.
- A rendered reading edition is regenerated from its Markdown; the HTML is
  never edited by hand.
- For every affected change apply REQ-002 through VER-002, including when
  AC-002 has no selected release claim to examine. Carry the result into
  each affected scope's examination. Check tools, selection and verification
  under DEL-03-01/AC-007, DEL-03-03/AC-007 and DEL-03-04/AC-006.
  Check data application formats, calculations and build handoffs under
  DEL-07-01/VER-007 and DEL-07-02/VER-006. Apply DEL-03-05/VER-005
  across package, tool and adherence withdrawals and DEL-05-03/AC-004
  to the earlier reduced edition. For the skill transition follow the
  consumer evidence through DEL-05-04, including the affected discovery,
  comparison and inactive distribution paths. Follow other affected uses from their
  declarations, including guidance and resources outside the edited paths.
  A checklist limited to this scope's acceptance criteria cannot establish
  compatibility. Identify affected uses from the change, caller sources, bundled selections
  and consumer contracts, including material outside the diff. Use App's
  edition-specific route for its affected selections. An available route or
  an older probe supplies no result for the final candidate.
- An independent reviewer runs the decisive comparisons at the reviewed
  commit for high-consequence changes, including publication and interfaces.
- Derivations are compared at adoption or on explicit selection, never
  routinely.

- **VER-001** — Judgment by a reader who did not write the guidance (follows it on an identified edition, outside any Git checkout), with comparison with a named reference (the stated revision's Git objects and the release checksum): download the edition's archive from its release, verify the checksum, extract and read a selected role or workflow and its resources without Git, copy one workflow package and compare its files with the revision's blobs, find the licence notice, confirm each tool guide the route points to states its dependencies, confirm the guidance leads to a published edition by default and presents following `main` as an explicit development choice, exercise an indicated tool with its stated prerequisites, withhold a required resource, and check effects, failure, recovery and any undeclared dependency against the guide. Try inspection and use of a skill without a running service and restore the prior selection after declining an adaptation.
- **VER-002** — Comparison with a named reference (each affected consumer's maintained contract or fixtures at its stated revision), executable check (run the maintained reader or fixtures on the exact change and affected final candidate) and judgment by the integration owner (inspect the covered uses, result and hold). An independent reviewer runs the decisive change-specific comparison at the reviewed commit even when AC-002 is inapplicable. Check the evidence in the affected consuming scopes. Try an incompatible case and a missing comparison. Verify a working supported path or coordinated adapter, or that the affected change stays held. Confirm both revisions, untouched inputs and pins, cases run and gaps. Report incompatibility as failure and unavailable or absent comparisons as unverified for the owner. Apply any additional checks of a selected claim. For the withdrawn claim it was an executable check (the probe, which observes the consumer's own reader capturing the stated package) and comparison with a named reference (the consumer's contract at the stated revision, and SHA-256 digests of the package files taken from the Library revision's Git blobs): in a disposable complete export of the consumer at the stated revision, attach the probe as a test module, run it offline against an unmodified export of the package, and read its result for byte equality, identity under relocation and under a changed resource, declaration reading and findings; confirm the export's reader source is unchanged and state both revisions with the result. Identify actual inputs outside the diff and repeat on the exact assembled bytes. For an edition-pinned route distinguish the baseline reader, refusal at the pin and a separate supported successor test.
- **VER-003** — Comparison with a named reference (the Git objects of the stated revision), an executable check (the renderer's `--check`, which observes only that the committed HTML equals a fresh render of the stated source) and judgment by the integration owner (reads the notes and the rendered form): identify the archive's revision with `git get-tar-commit-id`, extract the candidate and compare both the archive and the extracted tree in both directions with that revision's complete paths, bytes, modes and link targets, recompute the SHA-256, confirm `LICENSE.md` and the offered holdings' resources are present, verify each rendered edition against its identified committed Markdown and resources, run the render check, inspect changed editions offline at desktop and narrow widths, confirm unaffected editions are preserved, and read the notes for name, tag, dependencies, limitations and standing. For Q2, exercise surviving publication callers and the manual metadata test without the retiring operations. Before withdrawing coordination tests, trace the separate readiness helper's `python` and `all` plans to each actual receiving repository and run its checks there for every surviving use. Keep the operation until a supported route is verified or its caller withdrawn. Inspect archive members and extraction destinations against the approved host boundaries. Compare registrations, trigger state and starts before and after receipt and inspection when the Q6 host is available. Verify actual effects with an observable control. Without that evidence leave live non-activation unverified.
- **VER-004** — Judgment by a reviewer who did not write the account (reads it against `git diff <prior edition> <candidate>` and the pull requests integrated between them): for each changed holding a consumer may have selected, confirm the account gives its old and new basis, the reason, the change in meaning or use and the migration consequence, and that unknown consequences are marked unknown. Follow a renamed instruction, an unchanged caller and a prior edition to the actual recovery or hold.
- **VER-005** — Executable check (the procedure's own commands, which observe the release listing and the difference between two real bases) and judgment by the integration owner (reads what the exercise reports): from a clone whose selected basis is the prior edition, follow "Decide whether to update" with its command-line details, compare the complete difference, limit it to selected paths, try identical bases and an unavailable revision, and confirm the reader distinguishes partial coverage, no change and failure. Leave one consumer on its prior basis and have another use the account to retain a deliberate adaptation. Inspection leaves both selections unchanged. Try a comparison with no selected files and a declined update. Compare the original and local variation before and after.
- **VER-006** — Comparison with a named reference (the Git objects at each route's stated repository and revision): confirm private sources with their holder before reliance (I2), follow each recovery route from where it is documented, resolve its tag or revision, and compare the bytes relied on with that object; for a repository the examiner cannot read, say so and report nothing there as verified; read the guidance for anything that would restart archived work.
- **VER-007** — Executable check (the credential scan, which observes only the patterns it holds, in text files added or modified between two revisions) and judgment by the custodian of any consumer-derived fixture (that it is cleared): run `python3 tools/validation/validate_run_record_leaks.py --base <base> --head <head>` over the change and, for a candidate, over its whole tracked tree with the empty tree as base, and state what the scan does not cover.
- **VER-008** — Judgment by a reader who did not write the outputs (reads the guidance, the candidate's notes and, where a claim is selected, the qualification result): take each allocation in CLM-002 and each act in CLM-003 in turn and look for text that takes it over, for any statement of release, adoption or acceptance, and for a register, registry or separate history.
- **VER-009** — Judgment by a reader who did not write the method (works one real adapted project document against its Library source at a prior and a target edition): follow the method step by step, record whether each act in AC-009 can be taken from the text alone, and read it for any write in another project or any required report, checker or routine comparison. On the same material compare the optional IF-30 result with the direct reading. Change only a resource or a tool restriction. Test an unavailable predecessor and a partial comparison. Confirm that a candidate comparison alone leaves the adoption reference unchanged. Repeat with an adapted Agent Skill. Try a nested `metadata.upstream` object, an undecided Q5 format and an unverified source separately. Check refusal of each recording and preservation of the prior record and local differences. For a supported form check the actual published bytes and complete reconciliation before advancing it.

- **VER-010** — Comparison with a named reference, the [Library 4.1.0 selection](../../../docs/PRD.md#lib-07--support-work-from-intent-through-change) and each method's identified working case. Compare an adapted project entry with the prior and proposed published sources. Remove the prior source and repeat from the instructions alone. Exercise the comparison skill on the adapted Agent Skill in VER-009. Inspect the resulting metadata for string keys and values and confirm the Q5 hold even when the general document schema accepts the nested object. For V8 compare origin, bindings, tool and role limits, external links and missing support in a clean extraction. For V10 vary a related expression and trace the consequence both ways. For changed conduct use V4 with a fresh agent on a failure and a prior success. Have the receiving practitioner judge any change in interpretation.

## Governing Values and Decisions — Axiology

- **AX-001** — The consumer chooses. Better is fewer things a consumer must take on trust to know what they hold and what changed: fewer statements in the guidance or the notes that cannot be checked against the release, the archive or Git. That may never be gained by acting for the consumer; no route updates, adopts or implies adoption on a consumer's behalf, and publication stays with the owner.
- **AX-002** — Source identity and truthful standing. Better is fewer claims in the guidance, the notes or a qualification that reach further than the examination behind them. That count may never be improved by leaving out a failed or partial result, or by reporting one as no change.
- **AX-003** — Ordinary means and the least maintained material. Better is less maintained text and fewer bespoke artefacts per edition for the same consumer result. That economy may never drop a notice, a required resource, a stated dependency, a known limitation or a recovery route.

## Output and Evaluation Matrix

AC-007 and AC-008 apply to every output. Each is listed once, against the
output that carries most of what it examines.

| Output | Objective refs | Requirement/claim refs | Acceptance refs | Verification refs | Evidence expectation |
|---|---|---|---|---|---|
| OUT-001 | OBJ-001, OBJ-002, OBJ-005, OBJ-007 | REQ-001, CLM-001 | AC-001 | VER-001 | What the route must allow, and that a published edition is the default, comes from PRD R13, R15, R17 and A6. The obtained bytes are compared with the stated revision's Git objects and the release checksum, which the guidance did not write. Whether the text is enough is judged by a reader who did not write it. |
| OUT-002 | OBJ-003, OBJ-005 | REQ-002, CLM-005 | AC-002 | VER-002 | For every affected change, apply REQ-002 through VER-002 and the consuming scopes. Verify the actual reader result and hold or adapter under LIB-10. AC-002 concerns only a selected release claim. The withdrawn probe compared against Git blob digests for its original package only. |
| OUT-003 | OBJ-002, OBJ-003, OBJ-005 | REQ-003 | AC-003 | VER-003 | What a candidate must carry comes from PRD R15 and A7 and the definition of an edition in the Ontology. Compare the archive and extraction with committed objects and surviving publication uses with the actual caller plans and results. The render check compares committed HTML with the renderer's own fresh output, so it only guards against divergence; the rendered form is judged by reading it. |
| OUT-004 | OBJ-003, OBJ-005 | REQ-004 | AC-004 | VER-004 | What an account must explain comes from PRD R16. It is compared with the actual Git difference between the two bases by a reviewer who did not write it. |
| OUT-004 | OBJ-003, OBJ-005 | REQ-004 | AC-005 | VER-005 | What the procedure must do, including that a failed comparison is not "no change", comes from PRD R16 and A7. The comparison is produced by Git and the hosting service's release listing on two real bases. |
| OUT-004 | OBJ-003, OBJ-005, OBJ-008 | REQ-009 | AC-009 | VER-009 | An independent reader applies REQ-009 under PRD R13, R16 and LIB-15 to a real adapted document and an adapted skill, with the Q5 decision or hold visible. |
| OUT-005 | OBJ-003, OBJ-005 | REQ-005, CLM-004 | AC-006 | VER-006 | What must stay recoverable comes from SOW-0026 and PRD R15. Bytes are compared with the Git objects at each route's stated source. |
| OUT-003 | OBJ-002, OBJ-005 | REQ-006, CLM-003 | AC-007 | VER-007 | What may be public comes from PRD R17. The credential scan is the Library's own tool: a pass shows none of the patterns it holds in the text files it read. Clearance is the custodian's judgment. |
| OUT-001 | OBJ-003, OBJ-005 | REQ-007, REQ-008, CLM-002, CLM-003 | AC-008 | VER-008 | The sibling allocation comes from decomposition §§8–9 and the reserved acts from PRD §2.3, R15 and R16. Judged by a reader who did not write the outputs. |
| OUT-004 | OBJ-002, OBJ-007 | REQ-010 | AC-010 | VER-010, VER-002 | An adopter can preserve a local difference and distinguish incomplete comparison from reconciled adoption. |
