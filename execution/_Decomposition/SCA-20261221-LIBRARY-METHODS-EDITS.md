---
name: library-methods-proposed-edits
description: Inspect the exact four changes proposed for the Library's division, registers and maintained software map.
metadata:
  kind: proposal
  surface: reference
---
# Proposed edits · SCA-20261221-LIBRARY-METHODS

Read the [Group 2 plan](SCA-20261221-LIBRARY-METHODS.md) for the
decision, limits and separate conditional changes. These are the
only four proposed edits in the candidate. This companion is itself
review material. The content in each block is a zero-context Git diff
against `e1383cab8a19a9ee3c243aa925ac6d2a80a4f410`. In the source file,
Git reads the four blocks in sequence. Check the full preimage and
resulting blob IDs. Do not rely on a copy of the rendered text.

[Scope items](#scope-items) · [Deliverables](#deliverables) ·
[Working division](#working-division) · [Maintained map](#maintained-map)

## Scope items

```diff
diff --git a/execution/_Decomposition/ScopeLedger.csv b/execution/_Decomposition/ScopeLedger.csv
index 2a9aa79280474b997c02ae2e772d25a47c628761..5795081332bc060b7cc917736a530ff7977f17c5 100644
--- a/execution/_Decomposition/ScopeLedger.csv
+++ b/execution/_Decomposition/ScopeLedger.csv
@@ -4 +4 @@ SOW-0002,IN,"Let readers establish purpose, applicability, standing, inputs, res
-SOW-0003,IN,"Support directed search, reference following and structured queries with source identity, inferred connections and coverage gaps visible.",LIB-01;LIB-09;V1,PKG-01,DEL-01-01;DEL-03-03;DEL-03-01,OBJ-001;OBJ-007,D1,FALSE,A contributor reads selected sources. Index maintenance is covered by SOW-0065.
+SOW-0003,IN,"Support search, references and structured queries by purpose or by a situation encountered. Show sources, inferred connections and coverage gaps. Allow several readings and an uncategorized discovery.",LIB-01;LIB-09;V1;LIB-14;V10,PKG-01,DEL-01-01;DEL-03-03;DEL-03-01,OBJ-001;OBJ-007,D1;D10,FALSE,A contributor reads selected sources. Index maintenance is covered by SOW-0065.
@@ -8 +8 @@ SOW-0006,IN,"Find the cause of a discrepancy between a claim and the work. Ident
-SOW-0007,IN,"Follow a change through affected guidance, tools, publications and uses. Reconcile each account or identify the earlier basis it describes.",LIB-05;LIB-13;V4;V7,PKG-04,DEL-04-01,OBJ-003;OBJ-009,D1,FALSE,Account for derivatives as well as sources.
+SOW-0007,IN,"Trace a practice into skills, executable definitions, tools, examples, publications and actual uses, and each expression back to the practice. Reconcile differences or identify the earlier basis they describe.",LIB-05;LIB-13;V4;V7;LIB-14;V10,PKG-04,DEL-04-01,OBJ-003;OBJ-009,D1;D10,FALSE,Include an unchanged caller still using an earlier rule.
@@ -45 +45 @@ SOW-0043,IN,"Let a learner practise a judgment using the books, courses, example
-SOW-0044,IN,"Let a recipient compare a local variation with the original, keep it local and decline publication, maintenance or adoption.",LIB-04;LIB-09;V2;V6,PKG-05,DEL-05-01,OBJ-005;OBJ-008,,FALSE,Compare local adaptations with the prior and proposed source where available.
+SOW-0044,IN,"Let a recipient privately compare an adaptation with the original and a proposed replacement, retain deliberate differences and decline registration, publication, maintenance or adoption.",LIB-04;LIB-09;V2;V6;LIB-15;V8;Q5,PKG-05,DEL-05-01,OBJ-005;OBJ-008,D11,TRUE,"Q5. Without a predecessor, state what history cannot be established. Only a complete reconciliation with the published source advances that edition."
@@ -52 +52 @@ SOW-0050,IN,Have someone outside both conversations try the challenged method on
-SOW-0051,IN,Deliver the shared roles and the 21 active workflow packages as an identifiable selection with their required resources.,LIB-07;V1;V5,PKG-02,DEL-02-01;DEL-05-03;DEL-03-03,OBJ-002;OBJ-007,D4,FALSE,"The 21 names in LIB-07 fix the transition set, not a quota."
+SOW-0051,IN,Keep the roles and 21 readable workflow packages with their required resources identifiable and recoverable on the earlier 4.1.0 basis.,LIB-07;V1;V5;LIB-08;V8,PKG-02,DEL-02-01;DEL-05-03;DEL-03-03,OBJ-002;OBJ-007,D4;D10,FALSE,The prior transition keeps its own evidence. SOW-0081 carries all 21 methods forward. No continuing quota.
@@ -66 +66 @@ SOW-0064,IN,Establish the development environment early and use design or execut
-SOW-0065,IN,"Maintain selection by source, role and method. Check generated indexes against their sources, expose collisions and block fallback from malformed higher-priority entries.",LIB-01;LIB-09;V1,PKG-03,DEL-03-03;DEL-01-01,OBJ-001;OBJ-005;OBJ-007,,TRUE,I5. Exercise the combining reader across origins and check the actual consumer separately.
+SOW-0065,IN,"Preserve selection by qualified origin, role and method across forms. Verify generated indexes, expose collisions, block fallback from malformed higher entries and prevent a lost restriction from widening eligibility.",LIB-01;LIB-09;V1;LIB-15;V8;Q5,PKG-03,DEL-03-03;DEL-01-01,OBJ-001;OBJ-005;OBJ-007,D11,TRUE,I5 and Q5. Compare actual consumers separately. A legacy selection can never execute a workflow. Preserve command bindings and distinguish delivery from enforcement.
@@ -69 +69 @@ SOW-0067,IN,"Remove dedicated tools with their last retiring uses while retainin
-SOW-0068,IN,"End the five bundled skills while supporting validation, indexing and selection of locally supplied and future skills.",LIB-08;V5,PKG-03,DEL-03-05;DEL-03-03;DEL-05-03,OBJ-005;OBJ-007,D4,TRUE,Q2. Demonstrate local selection with no skills bundled.
+SOW-0068,IN,"Keep the five earlier skills retired. Validate, index and resolve a local skill both without bundled skills and with the new selection. Retain support for future skills.",LIB-08;V5;LIB-15;V8;Q2,PKG-03,DEL-03-05;DEL-03-03;DEL-05-03,OBJ-005;OBJ-007,D4;D10,TRUE,Q2. DEL-03-05 and DEL-05-03 cover only the earlier withdrawal. DEL-03-03 repeats local selection with the new bundle.
@@ -72 +72 @@ SOW-0070,IN,Incorporate read-only orientation to unfamiliar software in environm
-SOW-0071,IN,Support amendment and examination of its actual consequences on current projects without the old lifecycle procedures.,LIB-07;LIB-08;V4;V5,PKG-06,DEL-06-03,OBJ-002;OBJ-003,D4,FALSE,"Distinguish authorization, implementation and propagation through scope-change and audit-scope-closure."
+SOW-0071,IN,"Maintain the amendment and independent closure methods without the old lifecycle procedures. From instructions and project sources alone, trace each accepted action beyond the diff and withhold closure on missing evidence.",LIB-07;LIB-08;V4;V5;LIB-17;V9,PKG-06,DEL-06-03,OBJ-002;OBJ-003,D4;D12,FALSE,"Distinguish authorization, implementation and propagation through scope-change and audit-scope-closure."
@@ -80,2 +80,9 @@ SOW-0078,IN,"Reconcile existing allocations, checks and affected consumers befor
-SOW-0079,IN,"Bring the combined evidence, results of validation, limits and unresolved findings to the owner for product acceptance.",LIB-05;LIB-13;§6 acceptance;§6 validation,PKG-08,DEL-08-02,OBJ-006;OBJ-008,D3,TRUE,I3. A release or adoption answers a different question.
-SOW-0080,IN,"Let people and agents develop and revise a reusable method from their work, inspect the proposed version and choose where to make it available.",LIB-04;LIB-07;LIB-09;V1;V2,PKG-02,DEL-02-01,OBJ-007;OBJ-008,,FALSE,Reuse carries no authorization from the original assignment.
+SOW-0079,IN,"Bring V1 through V10, interactions, actual validation in another undertaking, costs, limits and unresolved findings to the owner for product acceptance. Distinguish an unavailable comparison, no advantage and harm.",LIB-05;LIB-13;§6 acceptance;§6 validation;V8;V9;V10;Q8,PKG-08,DEL-08-02,OBJ-006;OBJ-008,D3;D13,TRUE,I3 and Q8. Keep earlier V1 through V7 evidence at its basis. Release and adoption have separate decisions.
+SOW-0080,IN,"Develop and revise a reusable method through conversation. Inspect a complete private skill draft, choose whether and where to register it and decide separately whether to commission executable coordination.",LIB-04;LIB-07;LIB-09;V1;V2;LIB-14;LIB-15;LIB-16;V8;V10,PKG-02,DEL-02-01,OBJ-007;OBJ-008,D10,FALSE,Recognition and reuse carry no assignment or permission. Keep drafts outside discovery and loaders.
+SOW-0081,IN,"Supply each of the 21 retained methods as an independently selectable Agent Skill from one maintained source. Account for the occasion, contribution, limits, experience and related expressions. Compare each complete package with an earlier working use.",LIB-07;LIB-14;LIB-15;V8;Q5,PKG-02,DEL-02-01;DEL-04-01;DEL-04-02;DEL-04-03;DEL-05-01;DEL-06-01;DEL-06-02;DEL-06-03;DEL-07-01;DEL-07-02,OBJ-002;OBJ-007,D10,TRUE,Q5. Each method stays with its author. Include required support or check external prerequisites. SOW-0086 covers their use together.
+SOW-0082,IN,"Compare identified sources, adaptations, resources and effective restrictions repeatably. Report absent or ambiguous correspondences and distinguish no comparisons from agreement.",LIB-03;LIB-15;V8;Q5,PKG-03,DEL-03-03;DEL-05-01,OBJ-003;OBJ-005;OBJ-007,D11,TRUE,"Q5. DEL-03-03 supplies the operation. DEL-05-01 carries the interpretation. No automatic adoption, edits or mandatory check."
+SOW-0083,IN,"Supply one optional workflow following an accepted amendment. Allow inspection without evaluation. Keep the project read-only, effects on the chosen host within authority and interrupted runs accountable for outstanding effects.",LIB-11;LIB-16;LIB-17;V8;V9;Q6,PKG-03,DEL-03-06,OBJ-002;OBJ-004;OBJ-005,D12,TRUE,Q6. Check earlier selections on the enabled host. Keep dependencies of unfinished runs available or stop with limits explicit. The project controls deployment.
+SOW-0084,IN,"Have an independent participant compare the executable and instruction-only routes on the same actual accepted amendment. Follow consequences into use, including omissions, cost and what the next person receives.",LIB-12;LIB-17;V9;Q6,PKG-06,DEL-06-03,OBJ-003;OBJ-004;OBJ-006,D12,TRUE,Q6. Preserve independent closure without a runtime. Missing evidence or an inconclusive comparison establishes no advantage.
+SOW-0085,IN,"Develop and examine the six candidate practices with practitioners. Compare with existing guidance, try unfamiliar use and give grounds for keeping, revising or declining each.",LIB-04;LIB-18;V4;V10;Q7,PKG-06,DEL-06-04;DEL-08-02,OBJ-006;OBJ-007;OBJ-008,D13,TRUE,Q7 and I3. DEL-06-04 owns the cases and dispositions. DEL-08-02 separately examines transfer and cost where evidence permits.
+SOW-0086,IN,"Examine the combined transition in an extracted edition. Exercise earlier callers, independent use, refusal, recovery and receipt without activating the workflow.",LIB-09;LIB-10;LIB-11;LIB-15;LIB-16;V5;V6;V8;V9;Q2;Q5;Q6,PKG-05,DEL-05-04;DEL-05-01,OBJ-002;OBJ-005;OBJ-007,D13,TRUE,"Q2, Q5 and Q6. Use publication and reader checks. Inspect without evaluation. Claims about active triggers or a running host need a permitted trial."
+SOW-0087,OUT,Build or accept the separate vendor-data application as Library work.,LIB-06;§6 validation;Q9,PKG-07,,OBJ-007;OBJ-009,D13,TRUE,"Q9. The Program owner decides its home. Development awaits the practitioner’s own case. No project material, appointment or delivery dependency follows."
```

## Deliverables

```diff
diff --git a/execution/_Decomposition/Deliverables.csv b/execution/_Decomposition/Deliverables.csv
index 8182cd64f69c8f3b98a7f336f49aff1365355dbd..8cecbbfcaf350db42187abd2b2efef79a0dc40bd 100644
--- a/execution/_Decomposition/Deliverables.csv
+++ b/execution/_Decomposition/Deliverables.csv
@@ -2,2 +2,2 @@ DeliverableID,PackageID,Name,Description,Type,ResponsibleParty,AnticipatedArtifa
-DEL-01-01,PKG-01,A route into the selected Library,"Take a question to the applicable source and work. Show standing, missing resources and limits.",Discovery guide,Entry maintainer,Session and public entries;navigation in the workflow and publication guides;worked search,SOW-0001;SOW-0002;SOW-0003;SOW-0065;SOW-0066,OBJ-001;OBJ-002;OBJ-005;OBJ-007,M,One route through several entries,On entry,DEL-01-01_library-discovery-guide
-DEL-02-01,PKG-02,Maintaining a holding,"Receive a change, establish authority, verify it under the preceding rules and recover interrupted work.",Maintenance instructions,Maintenance lead,Role texts and registry content;standing guidance;workflow template and creation method;custody instructions,SOW-0004;SOW-0005;SOW-0008;SOW-0010;SOW-0017;SOW-0018;SOW-0021;SOW-0045;SOW-0046;SOW-0051;SOW-0080,OBJ-002;OBJ-003;OBJ-004;OBJ-005;OBJ-007;OBJ-008,L,"One change across shared roles, authoring and recovery",Before relying on revised instructions,DEL-02-01_maintenance-procedures
+DEL-01-01,PKG-01,A route into the selected Library,"Take a question to the applicable source and work. Show standing, missing resources and limits.",Discovery guide,Entry maintainer,Session and public entries;method and publication navigation;search by purpose and occasion,SOW-0001;SOW-0002;SOW-0003;SOW-0065;SOW-0066,OBJ-001;OBJ-002;OBJ-005;OBJ-007,M,One route through several entries,On entry,DEL-01-01_library-discovery-guide
+DEL-02-01,PKG-02,Maintaining a holding,"Receive a change, establish authority, verify it under the preceding rules and recover interrupted work.",Maintenance instructions,Maintenance lead,Role texts and registry content;standing guidance;skill authoring and the choice of coordination;custody instructions;complete skills and prior-use comparisons for the assigned methods,SOW-0004;SOW-0005;SOW-0008;SOW-0010;SOW-0017;SOW-0018;SOW-0021;SOW-0045;SOW-0046;SOW-0051;SOW-0080;SOW-0081,OBJ-002;OBJ-003;OBJ-004;OBJ-005;OBJ-007;OBJ-008,L,"One change across shared roles, authoring and recovery",Before relying on revised instructions,DEL-02-01_maintenance-procedures
@@ -8 +8 @@ DEL-03-02,PKG-03,Recovery of the former evaluator,Keep the former evaluator reco
-DEL-03-03,PKG-03,Selection from identified sources,"Keep role, workflow and skill descriptions, generation and resolution in agreement for each origin.",Selection software,Discovery tool maintainer,Metadata validators;catalog schema;generated index;resolver and brief normalization;usage and fixtures,SOW-0003;SOW-0009;SOW-0024;SOW-0041;SOW-0051;SOW-0065;SOW-0066;SOW-0068;SOW-0074;SOW-0075,OBJ-001;OBJ-002;OBJ-005;OBJ-007;OBJ-008,L,One identity carried from authorship to the maintained reader,Before changing the selection,DEL-03-03_method-selection
+DEL-03-03,PKG-03,Selection from identified sources,"Validate, identify, resolve and compare method packages and restrictions across supported selections.",Selection software,Discovery tool maintainer,Metadata validators;catalog schema;generated index;resolver and brief normalization;comparison operation;usage and fixtures,SOW-0003;SOW-0009;SOW-0024;SOW-0041;SOW-0051;SOW-0065;SOW-0066;SOW-0068;SOW-0074;SOW-0075;SOW-0082,OBJ-001;OBJ-002;OBJ-003;OBJ-005;OBJ-007;OBJ-008,L,One selection or comparison at a time using the same eligibility decision. Check each affected reader.,Before changing the selection,DEL-03-03_method-selection
@@ -11,4 +11,5 @@ DEL-03-05,PKG-03,Withdrawal of the retired holdings,"Withdraw each selected pack
-DEL-04-01,PKG-04,Reconciliation within a change,Follow authorized repairs into affected uses and compare the actual localities with their allocation.,Change reconciliation,Change integrator,Bounded method and invocation passages;corrections to affected work;examination of formed localities,SOW-0006;SOW-0007;SOW-0012;SOW-0013;SOW-0014;SOW-0045;SOW-0063;SOW-0078,OBJ-002;OBJ-003;OBJ-004;OBJ-005;OBJ-007;OBJ-008;OBJ-009,M,Follow one actual change and its immediate uses,With the change,DEL-04-01_library-reconciliation
-DEL-04-02,PKG-04,Reflection on practice,Maintain the accepted formation basis and examine with the owner when experience warrants changing practice.,Reflective account,Library Agent 0 with the owner,Decomposition and decisions;reflective guidance;Chirality in Practice and its worked cases,SOW-0011;SOW-0014;SOW-0016;SOW-0026;SOW-0046,OBJ-002;OBJ-003;OBJ-004;OBJ-005;OBJ-006;OBJ-008,L,A single reflective question tied to the formation decision and relevant practice,When a goal or practice is disputed,DEL-04-02_reflective-review
-DEL-04-03,PKG-04,Reconciliation across an undertaking,Trace obligations to evidence and actual capabilities back to accountable work. Check authorized repairs.,Whole-undertaking comparison,Reconciliation lead,Current reconciliation method;coverage and correction findings in the undertaking being examined,SOW-0062,OBJ-002;OBJ-003,L,One defined population and both directions of the comparison,On a selected whole undertaking,DEL-04-03_whole-reconciliation
-DEL-05-01,PKG-05,Independent reuse and publication,"Obtain, compare, qualify and recover identified editions and adaptations. Prepare the publication candidate.",Edition and use guide,Publication maintainer,"Consumer and licence guidance;derivation method;archive builder;manual renderer;edition, comparisons and recovery routes",SOW-0009;SOW-0019;SOW-0020;SOW-0022;SOW-0023;SOW-0024;SOW-0025;SOW-0026;SOW-0044;SOW-0067,OBJ-001;OBJ-002;OBJ-003;OBJ-005;OBJ-007;OBJ-008,L,One identified edition and its affected readers,At interface change and candidate preparation,DEL-05-01_consumer-use-guide
+DEL-03-06,PKG-03,Optional amendment workflow,"Coordinate authorized inquiries, waits and fresh examination of an accepted change without writing to the project.",Executable definition,Workflow software maintainer,One versioned definition;host and recovery guidance;controlled trial cases,SOW-0083,OBJ-002;OBJ-004;OBJ-005,L,One workflow across one host boundary. Keep the inquiry and independent judgment with their owners.,Before relying on executable coordination,DEL-03-06_amendment-workflow
+DEL-04-01,PKG-04,Reconciliation within a change,"Follow a change through localities, related expressions and uses. Trace each result back to its authority.",Change reconciliation,Change integrator,Bounded method and invocation passages;corrections to affected work;examination of formed localities;complete skills and prior-use comparisons for the assigned methods,SOW-0006;SOW-0007;SOW-0012;SOW-0013;SOW-0014;SOW-0045;SOW-0063;SOW-0078;SOW-0081,OBJ-002;OBJ-003;OBJ-004;OBJ-005;OBJ-007;OBJ-008;OBJ-009,M,Follow one actual change and its immediate uses,With the change,DEL-04-01_library-reconciliation
+DEL-04-02,PKG-04,Reflection on practice,Maintain the accepted formation basis and examine with the owner when experience warrants changing practice.,Reflective account,Library Agent 0 with the owner,Decomposition and decisions;reflective guidance;Chirality in Practice and its worked cases;complete skills and prior-use comparisons for the assigned methods,SOW-0011;SOW-0014;SOW-0016;SOW-0026;SOW-0046;SOW-0081,OBJ-002;OBJ-003;OBJ-004;OBJ-005;OBJ-006;OBJ-007;OBJ-008,L,A single reflective question tied to the formation decision and relevant practice,When a goal or practice is disputed,DEL-04-02_reflective-review
+DEL-04-03,PKG-04,Reconciliation across an undertaking,Trace obligations to evidence and actual capabilities back to accountable work. Check authorized repairs.,Whole-undertaking comparison,Reconciliation lead,Current reconciliation method;coverage and correction findings in the undertaking being examined;complete skills and prior-use comparisons for the assigned methods,SOW-0062;SOW-0081,OBJ-002;OBJ-003;OBJ-007,L,One defined population and both directions of the comparison,On a selected whole undertaking,DEL-04-03_whole-reconciliation
+DEL-05-01,PKG-05,Independent reuse and publication,"Obtain, compare, qualify and recover editions and adaptations. Check inert receipt and affected consumers.",Edition and use guide,Publication maintainer,"Consumer and licence guidance;derivation method;archive builder;manual renderer;edition, comparisons and recovery routes;complete skills and prior-use comparisons for the assigned methods",SOW-0009;SOW-0019;SOW-0020;SOW-0022;SOW-0023;SOW-0024;SOW-0025;SOW-0026;SOW-0044;SOW-0067;SOW-0081;SOW-0082;SOW-0086,OBJ-001;OBJ-002;OBJ-003;OBJ-005;OBJ-007;OBJ-008,L,One identified edition and its affected readers,At interface change and candidate preparation,DEL-05-01_consumer-use-guide
@@ -16,5 +17,7 @@ DEL-05-03,PKG-05,The reduced offering,Integrate the selected withdrawals and rep
-DEL-06-01,PKG-06,Defining work from evidence,"Support a brief, a working design basis or software intent and the conditions for acting on it.",Work definition methods,Work definition maintainer,Brief and memorandum guidance;forward and reverse software intent methods;need and route guidance with conditional examples,SOW-0013;SOW-0014;SOW-0052;SOW-0053;SOW-0054,OBJ-004;OBJ-007,L,One selected route from purpose and sources to a decision to proceed or wait,When deciding what can proceed,DEL-06-01_work-definition
-DEL-06-02,PKG-06,Division of an undertaking,Derive the shared method and preserve the distinct project and software examinations.,Decomposition method,Decomposition maintainer,Common guidance;two named methods and specialist resources;representative project and software cases,SOW-0011;SOW-0059;SOW-0060;SOW-0061,OBJ-002;OBJ-004;OBJ-007,L,Shared decisions must survive two different examinations,Before replacing either method,DEL-06-02_decomposition
-DEL-06-03,PKG-06,Establishing and changing a locality,Carry accepted work into a working environment and contract. Trace an amendment to its consequences.,Locality methods,Setup maintainer,Setup and software activation guidance;scope authoring instructions;amendment and independent closure methods,SOW-0012;SOW-0064;SOW-0069;SOW-0070;SOW-0071,OBJ-002;OBJ-003;OBJ-004,L,Follow one locality through preparation and a change under current rules,On establishing or revising a locality,DEL-06-03_setup-and-scope
-DEL-07-01,PKG-07,A defensible application specification,"Support domain inquiry, trace, binding and a buildable specification with identified resources.",Specification system,Data design maintainer,"Domain, binding and specification methods;known-answer guidance;ontologies, patterns and projections;design and specification checkers;freeze tool and examples",SOW-0009;SOW-0024;SOW-0041;SOW-0055;SOW-0056;SOW-0057;SOW-0058,OBJ-001;OBJ-002;OBJ-005;OBJ-006;OBJ-007;OBJ-008,L,One design through its accepted specification and checks,Before handing a specification to a builder,DEL-07-01_data-design
-DEL-07-02,PKG-07,A result a practitioner can question,Exercise a build and its revision against independent expectations and the intended use.,Application conformance method,Application method maintainer,Build method;independent conformance cases and exercised example builds,SOW-0040;SOW-0042;SOW-0055;SOW-0056;SOW-0057;SOW-0058,OBJ-005;OBJ-006;OBJ-007;OBJ-008,L,One calculation and decision carried through a build and revision,With an accepted specification,DEL-07-02_data-conformance
+DEL-05-04,PKG-05,Combined skill transition,"Integrate and examine the 21 conversions, their joint use, remaining holds and recovery.",Transition comparison,Library Agent 0,Extracted candidate comparison;account of affected uses and dispositions,SOW-0086,OBJ-002;OBJ-005;OBJ-007,L,One edition and its earlier selection. Method owners supply individual comparisons.,For this transition only,DEL-05-04_skill-transition
+DEL-06-01,PKG-06,Defining work from evidence,"Support a brief, a working design basis or software intent and the conditions for acting on it.",Work definition methods,Work definition maintainer,Brief and memorandum guidance;forward and reverse software intent methods;need and route guidance with conditional examples;complete skills and prior-use comparisons for the assigned methods,SOW-0013;SOW-0014;SOW-0052;SOW-0053;SOW-0054;SOW-0081,OBJ-002;OBJ-004;OBJ-007,L,One selected route from purpose and sources to a decision to proceed or wait,When deciding what can proceed,DEL-06-01_work-definition
+DEL-06-02,PKG-06,Division of an undertaking,Derive the shared method and preserve the distinct project and software examinations.,Decomposition method,Decomposition maintainer,Common guidance;two named methods and specialist resources;representative project and software cases;complete skills and prior-use comparisons for the assigned methods,SOW-0011;SOW-0059;SOW-0060;SOW-0061;SOW-0081,OBJ-002;OBJ-004;OBJ-007,L,Shared decisions must survive two different examinations,Before replacing either method,DEL-06-02_decomposition
+DEL-06-03,PKG-06,Establishing and changing a locality,Carry accepted work into localities. Keep closure independently usable and compare both routes on an actual amendment.,Locality methods,Setup maintainer,Setup and activation guidance;scope authoring;amendment and independent closure methods;comparison of routes;complete skills and prior-use comparisons for the assigned methods,SOW-0012;SOW-0064;SOW-0069;SOW-0070;SOW-0071;SOW-0081;SOW-0084,OBJ-002;OBJ-003;OBJ-004;OBJ-006;OBJ-007,L,Follow one locality through preparation and a change under current rules,On establishing or revising a locality,DEL-06-03_setup-and-scope
+DEL-06-04,PKG-06,Practice trials,Develop six candidate practices with participants and establish the disposition and destination of each.,Method trials,Practice trials maintainer,Case exercises;trial material;decisions on contributions in their existing review,SOW-0085,OBJ-006;OBJ-007;OBJ-008,L,One practice and its prior alternative per exercise. Use the same comparison across the six cases.,Until the six proposals have dispositions,DEL-06-04_practice-trials
+DEL-07-01,PKG-07,A defensible application specification,"Support domain inquiry, trace, binding and a buildable specification with identified resources.",Specification system,Data design maintainer,"Domain, binding and specification methods;known-answer guidance;ontologies, patterns and projections;design and specification checkers;freeze tool and examples;complete skills and prior-use comparisons for the assigned methods",SOW-0009;SOW-0024;SOW-0041;SOW-0055;SOW-0056;SOW-0057;SOW-0058;SOW-0081,OBJ-001;OBJ-002;OBJ-005;OBJ-006;OBJ-007;OBJ-008,L,One design through its accepted specification and checks,Before handing a specification to a builder,DEL-07-01_data-design
+DEL-07-02,PKG-07,A result a practitioner can question,Exercise a build and its revision against independent expectations and the intended use.,Application conformance method,Application method maintainer,Build method;independent conformance cases and exercised example builds;complete skills and prior-use comparisons for the assigned methods,SOW-0040;SOW-0042;SOW-0055;SOW-0056;SOW-0057;SOW-0058;SOW-0081,OBJ-002;OBJ-005;OBJ-006;OBJ-007;OBJ-008,L,One calculation and decision carried through a build and revision,With an accepted specification,DEL-07-02_data-conformance
@@ -22 +25 @@ DEL-08-01,PKG-08,Teaching a distinction,Help a learner challenge an apparent rul
-DEL-08-02,PKG-08,Evidence from another undertaking,"Enable a fair comparison, examine what reached the recipient and bring the result and limits to the owner.",Validation in use,Library Agent 0,"Usable exercise and comparison material;cleared observations, costs and unresolved findings in the acceptance work",SOW-0042;SOW-0047;SOW-0048;SOW-0049;SOW-0050;SOW-0079,OBJ-006;OBJ-007;OBJ-008;OBJ-009,L,"One question, comparable work and a subsequent use. Participation is external.",At validation and product judgment,DEL-08-02_validation-in-use
+DEL-08-02,PKG-08,Evidence from another undertaking,"Examine transfer and cost independently. Bring V1 through V10, subsequent use, gaps and limits to the owner.",Validation in use,Library Agent 0,"Usable exercise and comparison material;cleared observations, costs and unresolved findings in the acceptance work",SOW-0042;SOW-0047;SOW-0048;SOW-0049;SOW-0050;SOW-0079;SOW-0085,OBJ-006;OBJ-007;OBJ-008;OBJ-009,L,"One question, comparable work and a subsequent use. Participation is external.",At validation and product judgment,DEL-08-02_validation-in-use
```

## Working division

```diff
diff --git a/execution/_Decomposition/PROJECT_DECOMP.md b/execution/_Decomposition/PROJECT_DECOMP.md
index 681080ad3185c2c5c1bed0b70ea4be50766da782..8690745ce0c5db007caf025c794b64e529914e0a 100644
--- a/execution/_Decomposition/PROJECT_DECOMP.md
+++ b/execution/_Decomposition/PROJECT_DECOMP.md
@@ -16,7 +16,6 @@ and [the amendment](#9-what-changes-and-when).
-The owner accepted [Group 1](successor/_LATEST_GROUP1.md) at `4f25d54`
-and Group 2 at `cd3d682`, with the [transition identifier correction](successor/_LATEST_GROUP2.md). The
-[acceptance pointer](_LATEST_ACCEPTED.md) identifies the governing
-revision, independent examination and preceding allocation. This text
-takes effect only on final acceptance. Until each scope is amended,
-its earlier commitments, checks and meaning under the
-[predecessor](https://github.com/sgttomas/chirality-library/blob/2fb826235e1d7c859f2498bc3f6e21c31214a7b0/execution/_Decomposition/PROJECT_DECOMP.md) continue to govern that work.
+The [acceptance pointer](_LATEST_ACCEPTED.md) identifies the division
+in force. The [decisions on SCA-20261221-LIBRARY-METHODS](https://github.com/sgttomas/chirality-library/pull/98)
+bind the scope, exact edits and independently examined result separately.
+Use the preceding allocation until the final decision takes effect.
+Until each local contract is revised, keep its earlier criteria and
+hold the affected departure. Other work can continue.
@@ -52,12 +51,6 @@ we have missed a responsibility or a connection between contributions.
-| [Accepted product requirements](https://github.com/sgttomas/chirality-library/blob/2fb826235e1d7c859f2498bc3f6e21c31214a7b0/docs/PRD.md) at [the merge of PR 86](https://github.com/sgttomas/chirality-library/commit/2fb826235e1d7c859f2498bc3f6e21c31214a7b0) | The owner accepted the whole document at reviewed head `42e6848e5ffb2f2138791ed166c6c5213351feca` and directed decomposition. [The decision](https://github.com/sgttomas/chirality-library/pull/86) covers LIB-01 through LIB-13, the transition and section 6 with Q1–Q4 open. No annex or exclusion from that document. |
-| [Program architecture](../../docs/SYSTEM_ARCHITECTURE.md#the-surfaces-of-the-program), [Framework](../../docs/thesis/CHIRALITY_FRAMEWORK.md#whose-capability-is-extended) and the examples | Grounds for interpretation. A description of a possible exchange cannot commit another project to supply it. |
-| [Predecessor](https://github.com/sgttomas/chirality-library/blob/031716443c329e8a412071674da62bbc48703a5e/docs/PRD.md), [earlier allocation](https://github.com/sgttomas/chirality-library/blob/2fb826235e1d7c859f2498bc3f6e21c31214a7b0/execution/_Decomposition/PROJECT_DECOMP.md#4-scope-ledger-reconciled-to-the-owner-direction), existing scopes and declarations | Source of inherited identities, obligations and departures. Earlier O, R and A references keep their earlier meanings. Older uses of Root can mean the Library. The historical evidence remains at its own revision. |
-| [Project method](../../workflows/project-decomp/resources/method.md#preparation-and-checkpoint-groups) and [contract](../../workflows/project-decomp/resources/contract.md) | `chirality-root:bundled:workflow:project-decomp` governs this mixed undertaking. The work uses the existing method while its successor is still to be developed. |
-| [Software examination](../../workflows/software-decomp/resources/method.md#group-1-preparation--basis-normalized-scope-vocabulary-objectives) and [current scope change](../../workflows/scope-change/resources/current-project.md#group-1--change-and-impact) | The former informs the software observations below. The latter governs the effects on accepted work. Review change and impact with this first decision, then examine exact changes and their consequences with the structural proposal. |
-
-The reference revision for existing material is
-`2fb826235e1d7c859f2498bc3f6e21c31214a7b0`. The accepted PRD has SHA-256
-`f38caefc2ae039904228f739b6e5fc9e7f0939434893402ae6c56a8ab004bf50`.
-The [reviewed catalog](https://github.com/sgttomas/chirality-library/blob/031716443c329e8a412071674da62bbc48703a5e/workflows/index.json)
-named by LIB-07 supplies the starting identities. A published edition and
-the revision a particular project uses can differ from both.
+| [Library PRD](https://github.com/sgttomas/chirality-library/blob/e1383cab8a19a9ee3c243aa925ac6d2a80a4f410/docs/PRD.md) at `e1383cab8a19a9ee3c243aa925ac6d2a80a4f410` | The [decision on #97](https://github.com/sgttomas/chirality-library/pull/97) accepts the entire document at reviewed head `f210bc2728ae1f9637ae509b05d134ab6cf5d579`, including LIB-01 through LIB-18 and section 6. No annexes or exclusions. Section 7 preserves open choices. |
+| [Group 1 change and impact](https://github.com/sgttomas/chirality-library/blob/6c74662da4c545243c4e06fc89ca45edfc62fa1e/execution/_Decomposition/SCA-20261221-LIBRARY-METHODS.md) and [amendment decisions](https://github.com/sgttomas/chirality-library/pull/98) | The owner accepted the impact at `6c74662`. The amendment retains the earlier identifiers and distinguishes the software, the method, the assembled transition and the trials. Only the final decision allows setup. |
+| [Preceding division](https://github.com/sgttomas/chirality-library/blob/e1383cab8a19a9ee3c243aa925ac6d2a80a4f410/execution/_Decomposition/PROJECT_DECOMP.md) and [its accepted basis](successor/_LATEST_ACCEPTED.md) | Preserve SCA-20261214-LIBRARY-SUCCESSOR, its corrected Group 2, audit and earlier chains. Read earlier O, R, A and section references against the [bases then in force](https://github.com/sgttomas/chirality-library/blob/e1383cab8a19a9ee3c243aa925ac6d2a80a4f410/execution/_Decomposition/PROJECT_DECOMP.md#2-basis-of-the-change). Older uses of Root can mean today's Library. |
+| [Project division](https://github.com/sgttomas/chirality-library/blob/e1383cab8a19a9ee3c243aa925ac6d2a80a4f410/workflows/project-decomp/resources/contract.md#mixed-undertakings), [software examination](https://github.com/sgttomas/chirality-library/blob/e1383cab8a19a9ee3c243aa925ac6d2a80a4f410/workflows/software-decomp/resources/product-structure.md) and [scope change](https://github.com/sgttomas/chirality-library/blob/e1383cab8a19a9ee3c243aa925ac6d2a80a4f410/workflows/scope-change/resources/current-project.md) | Use the Library at `e1383ca` for this amendment. The project method supplies the identities and disciplines. The software method supplies additional examinations for the executable parts. |
+| [Agent Skills specification](https://github.com/agentskills/agentskills/blob/217be548739f21d6008915c29aefe320ea1a90af/docs/specification.mdx) | Package convention for LIB-15. Q5 must reconcile adoption evidence with the string metadata format. |
+| [Program architecture](../../docs/SYSTEM_ARCHITECTURE.md#the-surfaces-of-the-program), [Framework](../../docs/thesis/CHIRALITY_FRAMEWORK.md#whose-capability-is-extended) and [4.1.0 methods](https://github.com/sgttomas/chirality-library/blob/3d7f6794cc0c180bff71706fe55ca86e71c3edaa/workflows/index.json) | Interpret the intended use and compare earlier practice. An example does not commit a participant or establish benefit. |
@@ -83 +76,4 @@ respective work until their amendments take effect.
-| Method | Reusable way of working | A workflow names and packages a method. A skill is a separately selectable instruction. A particular assignment supplies its own terms. |
+| Method | Reusable practice | One practice can be expressed in instructions, examples, operations and executable definitions. An assignment supplies the actual purpose and authority. |
+| Skill | Agent Skill | Discoverable instructions and resources. A person may inspect a draft outside discovery. Neither recognition nor selection grants authority. |
+| Workflow | Executable coordination | A T3 Code definition is distinct from a run. Earlier editions call a readable method a workflow. Interpret an old selection at its original source. |
+| Delivery, enforcement | Material reaching an agent, actual constraints on action | A resolver can establish what it selected and permitted under stated inputs. Only the host can establish what it supplied or enforced. |
@@ -100,9 +96,9 @@ protection on the way the work is done.
-| OBJ-006 | A person and agent elsewhere can pursue a consequential question they encountered through the Library, including whether the intended work is worth doing. | Bring an unfamiliar job. Identify an alternative, a justified refusal or a reason to continue. Compare with equally capable agents and ordinary resources. Look for another explanation and for effort shifted to others. |
-| OBJ-007 | A recipient can use a contribution without its author and recognize where reliance must stop. | V1 to V3. Trace a displayed result back to its basis. Change the use while keeping the data fixed. See whether the recipient can detect the loss of adequacy. |
-| OBJ-008 | Another participant can learn a distinction, challenge it and return a case that changes how the practice itself can be examined. | V2, V3 and V4. Keep the earlier version. Try a change outside its original circumstances, including a case where declining the change is justified. |
-| OBJ-009 | A reader can examine and challenge the Program's account of its identity and relationships without speaking for another participant. | V7. Separate the author's proposition, another project's commitment, observed behaviour and a possible future use. Identify who can change each. |
-| OBJ-001 | A maintainer can locate the applicable holdings, instructions, basis, work and unresolved conditions for a bounded undertaking. | V1. Begin at the entry, then try a missing resource or a collision of names. |
-| OBJ-002 | A maintainer can prepare, verify, integrate and recover a change using the Library, including a change to the means of maintenance. | V4 and V5. Examine both the result and the method used, including interruption. |
-| OBJ-003 | A scoped change leaves affected accounts, grounds, actions and values coherent for their uses or exposes the unresolved conflict for decision. | V2, V4 and V7. Follow a change of meaning into a second form or a dependent use. |
-| OBJ-004 | Participants can coordinate action from local goals and actual input conditions, revising the route as evidence changes. | V4. Meet a preliminary use and leave a later one held. Continue independent work without requiring a complete graph. |
-| OBJ-005 | Consumers can obtain identified material, inspect changes and choose adoption while the Library preserves history and prepares dependable editions. | V1, V5 and V6. Leave one copy on its prior basis and exercise an affected reader with an incompatible change. |
+| OBJ-006 | A person and agent elsewhere can pursue a consequential question they encountered through the Library, including whether the intended work is worth doing. | Bring an unfamiliar job. Identify an alternative, a justified refusal or a reason to continue. Compare with equally capable agents and ordinary resources. Look for another explanation and for effort shifted to others. V8, V9 and V10. Compare the two routes on one amendment and ask who can still recognize a bad use later. |
+| OBJ-007 | A recipient can use a contribution without its author and recognize where reliance must stop. | V1 to V3. Trace a displayed result back to its basis. Change the use while keeping the data fixed. See whether the recipient can detect the loss of adequacy. V8, V9 and V10. Use a complete skill without the runtime and identify which input an interrupted result relied on. |
+| OBJ-008 | Another participant can learn a distinction, challenge it and return a case that changes how the practice itself can be examined. | V2, V3 and V4. Keep the earlier version. Try a change outside its original circumstances, including a case where declining the change is justified. V8, V9 and V10. Challenge a local variation on unfamiliar work and decide what deserves to travel. |
+| OBJ-009 | A reader can examine and challenge the Program's account of its identity and relationships without speaking for another participant. | V7. Separate the author's proposition, another project's commitment, observed behaviour and a possible future use. Identify who can change each. V10. Find who owns the changed account and which other expression still implies the old commitment. |
+| OBJ-001 | A maintainer can locate the applicable holdings, instructions, basis, work and unresolved conditions for a bounded undertaking. | V1. Begin at the entry, then try a missing resource or a collision of names. V8 and V10. Try a qualified earlier selection and an unexpected occasion under a name collision. |
+| OBJ-002 | A maintainer can prepare, verify, integrate and recover a change using the Library, including a change to the means of maintenance. | V4 and V5. Examine both the result and the method used, including interruption. V8 and V9. Restore a deliberately omitted companion and resume a wait against a changed input. |
+| OBJ-003 | A scoped change leaves affected accounts, grounds, actions and values coherent for their uses or exposes the unresolved conflict for decision. | V2, V4 and V7. Follow a change of meaning into a second form or a dependent use. V8, V9 and V10. Trace a changed restriction to an unchanged caller or definition and challenge premature closure. |
+| OBJ-004 | Participants can coordinate action from local goals and actual input conditions, revising the route as evidence changes. | V4. Meet a preliminary use and leave a later one held. Continue independent work without requiring a complete graph. V8 and V9. Observe earlier selections with Workflows enabled and recheck the authority for a pending contribution when it returns. |
+| OBJ-005 | Consumers can obtain identified material, inspect changes and choose adoption while the Library preserves history and prepares dependable editions. | V1, V5 and V6. Leave one copy on its prior basis and exercise an affected reader with an incompatible change. V8 and V9. Decline a change, return to the recorded edition and check receipt without activation. |
@@ -119 +115 @@ this allocation. Read `SourceRef` against the accepted PRD. `LIB` entries
-identify requirements, `V` entries identify the seven examination cases
+identify requirements, `V` entries identify the ten examination cases
@@ -130,0 +127 @@ The scope statements and qualifications belong together.
+| SOW-0081 through SOW-0087 | Can a recipient use the skills alone, compare a local variation and decide whether executable coordination helps? Where does responsibility for a separate application stay? |
@@ -134,0 +132,6 @@ The scope statements and qualifications belong together.
+D1 through D4 retain the decisions for the [earlier transition](https://github.com/sgttomas/chirality-library/blob/e1383cab8a19a9ee3c243aa925ac6d2a80a4f410/execution/_Decomposition/PROJECT_DECOMP.md#readings-accepted-at-group-1).
+There, the reviewed index at `0317164` supplied 70 workflows and five
+skills. SOW-0051 records the retained selection. Its 21 methods at
+4.1.0 are the starting set for SOW-0081. D10 through D13 in section 8 carry
+the new scope. Neither transition creates an ongoing quota.
+
@@ -160,17 +163,5 @@ The scope statements and qualifications belong together.
-These are the Group 1 impacts on the current contracts.
-Section 9 specifies the resulting amendments. The source links identify the live scopes at the
-reference revision. The eight declarations contain 61 needs. Of the six
-reported as unknown, three lack an identified supplier within the Library,
-two refer to external history and one concerns an obsolete reporting
-proposal. I1, I2 and I4 below distinguish their consequences.
-
-| Existing scope | What to carry forward or reconcile before changing it |
-| --- | --- |
-| [DEL-01-01 · Discovery](../PKG-01/DEL-01-01/ScopeOfWork.md) | AC-001 to AC-005. Entry, named sources, working links and missing-resource behaviour must survive a smaller offering. Check what a recipient can find when a lens is preserved or a name retired. |
-| [DEL-02-01 · Maintenance](../PKG-02/DEL-02-01/ScopeOfWork.md) | Use the prior method for its replacement. Keep the frozen PDF campaign brief in CLM-003 byte-identical through removal of the surrounding machinery. Keep review and custody protections. |
-| [DEL-02-02 · Shared meaning](../PKG-02/DEL-02-02/ScopeOfWork.md) | AC-001 to AC-004. Retain the earlier sources' original standing. Examine new identity claims against public evidence. The three historical references in OUT-001 are held elsewhere. No new private prerequisite follows. |
-| [DEL-03-01 · Tools](../PKG-03/DEL-03-01/ScopeOfWork.md) | OUT-003 still names the preparation skill. REQ-001 and AC-001 still require legacy creation. Move guidance, replace that criterion with refusal without writes and retain AC-002's live readers. Keep affected-interface protection. Reconcile the obsolete external report condition. |
-| [DEL-03-02 · Former evaluator](../PKG-03/DEL-03-02/ScopeOfWork.md) | Preserve AC-007 and AC-008 on historical recovery and present absence. CLM-006 separately says the later evaluation methods stay. That is the clause affected by the new retirement. |
-| [DEL-04-01 · Reconciliation](../PKG-04/DEL-04-01/ScopeOfWork.md) | Retain same-change reconciliation. AC-003 concerns the seven founding localities. The later eighth locality has its own history. Test whole-undertaking coverage against the actual selected population. |
-| [DEL-04-02 · Reflection and formation](../PKG-04/DEL-04-02/ScopeOfWork.md) | Preserve AC-001's accepted decisions, audit and snapshot identities. Keep the book's examples qualified. Examine whether the next team can question a method, beyond the fact of an earlier reflection. |
-| [DEL-05-01 · Independent use](../PKG-05/DEL-05-01/ScopeOfWork.md) | Keep the release, inspection and recovery routes. The absence of a selected release claim in CLM-005 leaves REQ-002's protection for changed material in force. A consumer's choice remains its own. |
+The [preceding impact](https://github.com/sgttomas/chirality-library/blob/e1383cab8a19a9ee3c243aa925ac6d2a80a4f410/execution/_Decomposition/PROJECT_DECOMP.md#6-what-changes-for-the-existing-work)
+concerned eight localities and the reduction. This amendment starts
+with 21 and adds three. See the [accepted impact](https://github.com/sgttomas/chirality-library/blob/6c74662da4c545243c4e06fc89ca45edfc62fa1e/execution/_Decomposition/SCA-20261221-LIBRARY-METHODS.md#who-would-have-to-change-what)
+for the evidence and existing owners, and [section 9](#9-what-changes-and-when)
+for the propagation boundary.
@@ -180,29 +171,6 @@ proposal. I1, I2 and I4 below distinguish their consequences.
-- **Selection.** The [catalog](../../workflows/catalog.yaml) and
-  [index builder](../../tools/validation/build_workflow_index.py)
-  connect method packages to discovery. The [resolver](../../tools/workflow_runtime/README.md)
-  selects from a declared root. App has its [own initial list](https://github.com/sgttomas/chirality-app/blob/aff41d6d0beeae58353b29f9a97e837e9d2a56fd/apps/desktop/src/workflows.ts)
-  and [edition](https://github.com/sgttomas/chirality-app/blob/aff41d6d0beeae58353b29f9a97e837e9d2a56fd/apps/desktop/library.json)
-  at that revision. Its list names `project-setup-retained` and `review`.
-  Removing them here changes what a later adoption could supply. Their
-  presence on a list says nothing about frequency of use.
-- **Preparation.** [Current setup](../../workflows/project-setup/resources/current-project.md#structural-preparation)
-  calls `preparation` and the shell helpers. The same entry points can
-  still create the older layout. The [current helper](../../tools/scaffolding/current_locality.py)
-  and [setup checks](../../tools/validation/validate_setup_crosschecks.py)
-  use the [declaration reader](../../tools/deliverables/README.md).
-  A change here can affect both writing and reading. The data application
-  checkers and formats live [with the workflow](../../workflows/data-app-spec/WORKFLOW.md).
-  They survive the withdrawal of the separate DOMAIN procedures.
-- **Continuing uses.** [Test selection](../../tools/run_affected_tests.py)
-  still calls the software check selector. The [manual rendering test](../../tools/publication/test_render_manual_metadata.py)
-  sits with publication utilities. Removing directories on name alone
-  could disable checks needed to verify the next change. The [release
-  route](../../tools/release/README.md) uses the committed sources.
-  A local adaptation or an application's packaged copy may be on another
-  revision.
-- **Evidence from change.** In the [PRD's source comparison](https://github.com/sgttomas/chirality-library/pull/86),
-  five of the 25 merges examined changed software decomposition and
-  project setup together. Investigate that connection when proposing
-  boundaries. Co-change alone establishes neither the order of work nor
-  a reason to make the two one component. No existing Library product
-  structure is assumed.
+An absent execution companion has two possible explanations. The
+4.1.0 package may legitimately have none, or an adaptation may have
+lost a restriction. Compare with the identified source before applying
+a default. MOD-06 owns this distinction. A permissive default cannot
+establish which package a user intended. Check the same case through
+the index, direct resolution and the comparison operation.
@@ -212,19 +180,6 @@ proposal. I1, I2 and I4 below distinguish their consequences.
-At the reference revision, two disposable copies contained the same
-workflows, roles and tools. One also contained the five bundled skills.
-After rebuilding each index, the resolver loaded `project-setup` and its
-current instructions in both. Those instructions direct the reader to
-`preparation`. Selecting it separately succeeded only in the copy with
-skills. **The method could be found even after a step it needs was lost.**
-This comparison exercised discovery. It did not run setup.
-
-Moving the guidance into setup solves a different problem from changing
-what the old creation command does. The current criterion still requires
-that command to create the old layout. Its replacement must test refusal
-even in an empty destination, where writing an unwanted directory would
-change no existing bytes. Account for both changes before withdrawing the
-old route.
-
-Try the same order question on a lesson that cites a retiring method.
-Its reader may need the historically exact procedure or a way to carry out
-today's task. Those uses require different links. Check which reading the
-lesson teaches before choosing a replacement.
+Ten owners maintain the 21 methods. Eleven packages link outside their
+immediate directory at the starting revision. Distinguish reading from
+required inputs. Try a clean extraction and identify any external
+prerequisite. Before changing a shared resource, trace the effect on
+unchanged callers, historical references and a user who declines the
+change. Re-examine affected uses on the assembled revision.
@@ -246,3 +201,3 @@ The [PRD questions](../../docs/PRD.md#questions-to-carry-into-the-work)
-retain their original identifiers. Group 2 settled Q1 and I1. The owner then chose the preservation route in Q4.
-The additional issues
-below concern allocation or evidence. A missing answer limits the
+retain their identifiers. The earlier division settled Q1 and I1.
+The owner chose the preservation route in Q4. Read I2 through I5
+within their stated bounds. A missing answer limits the
@@ -254,2 +209,2 @@ dependent use. It does not turn an accepted outcome into optional work.
-| Q2 | Transition paths, including SOW-0020 and SOW-0066 | Before removal, the integrator establishes actual callers, shared uses and required recovery. Each affected project decides its adaptation. The owner settles changed commitments. |
-| Q3 | Further means of encounter, SOW-0033 | Before investing, the owner and prospective users compare with ordinary files and direct use. No additional application is selected. |
+| Q2 | Transition paths, including SOW-0020 and SOW-0066 | Before each move or removal, identify callers, constraints and recovery. Hold unresolved incompatibility for a supported path or coordinated adapter. Each consumer decides adoption. The owner settles changed commitments. |
+| Q3 | Additional interface, SOW-0033 | Compare any further interface with ordinary files and direct use before investing. This leaves the required discovery and selection work in scope. |
@@ -256,0 +212,5 @@ dependent use. It does not turn an accepted outcome into optional work.
+| Q5 | Skill sources and earlier selections, SOW-0044, SOW-0065, SOW-0081, SOW-0082 and SOW-0086 | Before changing distribution or supported forms, the Library owner decides the compatibility period and representation with evidence from DEL-03-03 and DEL-05-01. Include private variations, lost restrictions and recorded adoption. |
+| Q6 | Optional execution, SOW-0083, SOW-0084 and SOW-0086 | Static inspection can start now. Before evaluation, the host owner determines server, version, access, triggers, storage and recovery. DEL-03-06 must settle safe locations outside discovery and loaders. The Library owner chooses supported configurations from actual trials. |
+| Q7 | Candidate dispositions and further workflows, SOW-0085 | The Library owner decides which examined contributions to publish and whether to extend executable coordination. Only the first definition is allocated. |
+| Q8 | Edition claims, SOW-0079 | The owner judges V1 through V10 together with benefit, cost, missing evidence and affected readers. Integration, naming and release remain distinct. |
+| Q9 | Separate vendor application, SOW-0087 | The Program owner chooses its home. The practitioner first describes their own case and decides permitted use with the responsible participants. No field work or materials are assigned here. |
@@ -259,2 +219,2 @@ dependent use. It does not turn an accepted outcome into optional work.
-| I3 | Evidence in use, SOW-0047 to SOW-0050 and SOW-0079 | Identify a willing recipient, practical comparison and clearance before the trial. The integrator reports coverage and gaps. The owner judges adequacy at product acceptance. Declining an invitation is different from trying the method and finding no benefit. |
-| I4 | Prior evaluation terms, SOW-0076 | Before withdrawal, the Library and Root must reconcile their respective references to the retained holdings. The external need in DEL-03-01 concerns a common format no longer required. Preserve the original transfer evidence. |
+| I3 | Evidence in use, SOW-0047 to SOW-0050, SOW-0079 and SOW-0085 | Identify a willing recipient, practical comparison and clearance before the trial. The integrator reports coverage and gaps. The owner judges adequacy at product acceptance. Declining an invitation is different from trying the method and finding no benefit. |
+| I4 | Prior evaluation terms, SOW-0076 | Preserve the original transfer evidence. DEL-03-05 retains the cross-project reconciliation condition for the earlier withdrawal. The former common format is not required. Keep the former evaluator recoverable under DEL-03-02. |
@@ -276,3 +236,9 @@ is its numeric prefix for queries, localities and all tables below. This
-document is the working surface. The two CSVs are the authoritative
-companion registers. Snapshots and handoffs fix decisions for recovery.
-There is no derived publication or separate view of needs or progress.
+document is the working surface.
+
+**Companion inventory.** `ScopeLedger.csv` governs item statements,
+status, sources, objectives and allocation. `Deliverables.csv` governs
+contributions, reciprocal mappings and context. Both are authoritative.
+[PRODUCT_STRUCTURE.md](../PRODUCT_STRUCTURE.md) is the maintained software
+map. Keep the three structural sections aligned at amendment. Git and
+the pull request bind new decisions. Earlier snapshots remain evidence.
+There is no separate context register or derivative publication.
@@ -284 +250 @@ There is no derived publication or separate view of needs or progress.
-| PKG-03 | Executable maintenance support | Software engineering | Supply usable commands, their limits and working checks. Withdraw the selected packages and their dedicated operations. Decisions on content stay with the authors and owner. |
+| PKG-03 | Executable maintenance support | Software engineering | Supply the commands, selection, comparison and optional executable definition with checks and limits. Preserve the earlier withdrawal responsibilities. Method owners retain content and judgments. |
@@ -286,2 +252,2 @@ There is no derived publication or separate view of needs or progress.
-| PKG-05 | Independent reuse and publication | Technical publishing | Obtain, compare, qualify, render, prepare and recover editions. Integrate the smaller offering once. Release and adoption remain separate choices. |
-| PKG-06 | Methods for undertaking work | Knowledge engineering | Define, divide, set up and change work. The project using a method answers for the resulting product and its own contracts. |
+| PKG-05 | Independent reuse and publication | Technical publishing | Obtain, compare, qualify, render, prepare and recover editions. Integrate each authorized transition within its own scope. Release and adoption remain separate choices. |
+| PKG-06 | Methods for undertaking work | Knowledge engineering | Define, divide, set up and change work. Develop and examine candidate practices. The project using a method answers for the resulting product and its own contracts. |
@@ -297,0 +264,3 @@ resources. An operation embedded in guidance still has a tool maintainer.
+Names identify methods from 4.1.0. Each owner of those methods supplies
+the corresponding skills under SOW-0081, including source, conditions,
+limits, examples and comparisons against prior use.
@@ -307 +276 @@ resources. An operation embedded in guidance still has a tool maintainer.
-| DEL-03-03 | Metadata, generated index and resolver | Implement the discovery contract. DEL-01-01 chooses navigation and a host decides how to present its selection. |
+| DEL-03-03 | Metadata, generated index, resolver and comparison tool | Keep eligibility and source identity consistent. DEL-01-01 chooses navigation. DEL-05-01 owns interpretation of differences. The host controls delivery and enforcement. |
@@ -309,0 +279 @@ resources. An operation embedded in guidance still has a tool maintainer.
+| DEL-03-06 | One optional T3 Code definition | Coordinate authorized examination of an accepted amendment. Leave the project read-only, the method with DEL-06-03 and operation with the deploying project. |
@@ -314,0 +285 @@ resources. An operation embedded in guidance still has a tool maintainer.
+| DEL-05-04 | Combined transition of the 21 methods | Draw together the comparisons of the package owners. Check extraction, recovery and choices to decline. Refer losses and unresolved holds to their owners. |
@@ -317,0 +289 @@ resources. An operation embedded in guidance still has a tool maintainer.
+| DEL-06-04 | Six practice trials | Examine the LIB-18 candidates with practitioners. Establish each disposition and the destination of retained work. A case can end with no addition. |
@@ -355,0 +328,18 @@ resources. An operation embedded in guidance still has a tool maintainer.
+- **D10 · One practice, several forms.** Keep reusable instructions
+  with their current owners. Supply one maintained source per instruction.
+  Distinguish private drafts, accepted local variations and releases.
+  Let a person or agent find related expressions by purpose or occasion.
+- **D11 · Compare the intended sources.** The comparison operation belongs
+  with the selection software. Reuse its eligibility decisions. The
+  adoption method stays usable on its own. Preserve an unknown result
+  where evidence of enforcement or an earlier basis is unavailable.
+- **D12 · Separate inquiry from execution.** The software author can
+  demonstrate interruption and safe return. A participant independent
+  of implementation compares both routes. The closure examiner must
+  also be independent of authoring and applying the amendment.
+- **D13 · End the temporary work.** DEL-05-04 ends with the combined
+  comparison and disposition of losses. Incompatible changes stay held.
+  DEL-06-04 ends after all six dispositions, with a named willing
+  maintainer for any new holding. DEL-08-02 examines cost and transfer
+  separately. No duty passes to the earlier withdrawal teams.
+
@@ -358,6 +348,4 @@ resources. An operation embedded in guidance still has a tool maintainer.
-**Q1 · Accepted for the executable parts.** The Library ships several
-independently invoked tools, with common readers and contracts used in
-other repositories. Show the full division and allocation here. A thesis,
-a method, a course and the applications people build with them have no
-Module by virtue of being in the Library. Where an authored file is also
-an input contract, distinguish its content from the software that reads it.
+The Library ships tools that share readers and contracts with other
+repositories. The table covers executable parts. Where a method or
+teaching example supplies an input, distinguish its content from the
+software that reads it.
@@ -365,9 +353,17 @@ an input contract, distinguish its content from the software that reads it.
-The continuing rows describe accepted boundaries over existing tools.
-`accepted` records the design decision. The existing operations still
-need examination against the intended contracts.
-`retiring` means only the operations dedicated to retiring uses, subject
-to Q2. The rows do not authorize removal of a directory. Locations are
-relative to the repository, with `tools/` implied except for paths starting
-with a dot, `workflows/` or `docs/`. Where several decisions share a
-directory, the responsibility column distinguishes them. Setup must
-resolve the shared roots before attempting automatic routing. Present
+This is the full map for a product with several independently invoked
+tools. Read `accepted` as a design decision, including unbuilt work.
+`external` assigns responsibility for checking a reference version only.
+The changes to MOD-06, MOD-07 and IF-09 through IF-13, and additions
+MOD-22, MOD-23, IF-30 and IF-31, are target obligations. Compare
+[the preceding contracts](https://github.com/sgttomas/chirality-library/blob/e1383cab8a19a9ee3c243aa925ac6d2a80a4f410/execution/PRODUCT_STRUCTURE.md#interface-register) and the actual
+code when assessing an earlier use. Keep unmet targets visible.
+Use the [decision on the amendment](https://github.com/sgttomas/chirality-library/pull/98)
+before relying on the new allocation. Verify behaviour at the version in use.
+The [earlier structure](https://github.com/sgttomas/chirality-library/blob/ec3f0bdf8d03fee36f35c3d85dd65eb1d8c4448f/execution/PRODUCT_STRUCTURE.md)
+records MOD-15 through MOD-21 and IF-23 through IF-29. Those identifiers
+remain reserved. Their recovery and custody conditions continue to
+apply to historical material.
+
+Locations are relative to the repository root. Several decisions
+share a directory. Use the responsibility and the locality's code paths
+to resolve them. A directory match alone cannot route a change. Existing
@@ -378,10 +374,10 @@ checks select paths and suites, with consequence judged by effect.
-| MOD-01 | Declarations. Read and query local needs. | YAML interpretation, path matching, graph traversal and revision basis | PKG-03 | | Python, Git | deliverables | accepted |
-| MOD-02 | Scope. Detect and validate a contract and support explicit conversion. | Format discrimination, sections, fence reading and source parity | PKG-03 | | Python | scope_of_work, validation | accepted |
-| MOD-03 | Localities. Prepare and inspect selected paths. | Identity checks, safe writes and refusal | PKG-03 | MOD-01, MOD-02 | zsh, Python | scaffolding, validation | accepted |
-| MOD-04 | Coverage. Compare decomposition, scope and declarations. | Markdown order recognition, coverage and exception reporting | PKG-03 | MOD-01, MOD-02 | Python | validation | accepted |
-| MOD-05 | Semantic checks. Read preserved material and examine consistency. | Matrix and register interpretation against the selected format | PKG-03 | MOD-02 | Python, Git | validation | accepted |
-| MOD-06 | Method descriptions. Validate roles and packages and produce the index. | Metadata parsing, eligibility, containment and navigation rules | PKG-03 | | Python | validation, workflows, .agents/skills, agents registry at repository root | accepted |
-| MOD-07 | Selection. Resolve a declared origin, brief and resources. | Reference normalization and intersection of restrictions | PKG-03 | MOD-06 | Python | workflow_runtime | accepted |
-| MOD-08 | Publication boundaries. Check proposed inputs and changed material. | Revision selection, disclosure and structural checks | PKG-03 | | Python, Git | validation | accepted |
-| MOD-09 | Check selection. Choose and invoke applicable checks. | Profile matching, fallback and execution of selected commands | PKG-03 | | Python, Git | software_workflow, tools root for runner and profile | accepted |
-| MOD-10 | Design formats. Project the supported ontology into schemas. | LinkML subset, imports and schema projection | PKG-07 | | Python | workflows/data-app-spec/formats and its sibling tools | accepted |
+| MOD-01 | Declarations. Read and query local needs. | YAML interpretation, path matching, graph traversal and revision basis | PKG-03 | | Python, Git | tools/deliverables | accepted |
+| MOD-02 | Scope. Detect and validate a contract and support explicit conversion. | Format discrimination, sections, fence reading and source parity | PKG-03 | | Python | tools/scope_of_work, tools/validation | accepted |
+| MOD-03 | Localities. Prepare and inspect selected paths. | Identity checks, safe writes and refusal | PKG-03 | MOD-01, MOD-02 | zsh, Python | tools/scaffolding, tools/validation | accepted |
+| MOD-04 | Coverage. Compare decomposition, scope and declarations. | Markdown order recognition, coverage and exception reporting | PKG-03 | MOD-01, MOD-02 | Python | tools/validation | accepted |
+| MOD-05 | Semantic checks. Read preserved material and examine consistency. | Matrix and register interpretation against the selected format | PKG-03 | MOD-02 | Python, Git | tools/validation | accepted |
+| MOD-06 | Method descriptions. Validate roles, skill packages and earlier forms and generate the index. | Source identity, package completeness, eligibility, containment and navigation rules | PKG-03 | | Python | tools/validation, workflows, agents. New distribution roots subject to Q5. | accepted |
+| MOD-07 | Selection. Resolve a declared origin, brief, policy and resources. | Reference normalization, compatibility decisions and restriction intersection | PKG-03 | MOD-06 | Python | tools/workflow_runtime | accepted |
+| MOD-08 | Publication boundaries. Check proposed inputs and changed material. | Revision selection, disclosure and structural checks | PKG-03 | | Python, Git | tools/validation | accepted |
+| MOD-09 | Check selection. Choose and invoke applicable checks. | Profile matching, fallback and execution of selected commands | PKG-03 | | Python, Git | tools/software_workflow, tools | accepted |
+| MOD-10 | Design formats. Project the supported ontology into schemas. | LinkML subset, imports and schema projection | PKG-07 | | Python | workflows/data-app-spec/formats, workflows/data-app-spec/tools | accepted |
@@ -390,9 +386,5 @@ checks select paths and suites, with consequence judged by effect.
-| MOD-13 | Archive. Build and examine a complete edition. | Git object selection, member comparison, modes and integrity | PKG-05 | | Python, Git | release | accepted |
-| MOD-14 | Hosted verification. Run the short and full routes and report failure. | Event, run and failure handling across the hosting boundary | PKG-03 | MOD-01, MOD-06, MOD-08, MOD-09, MOD-12 | Actions, shell, Python | .github/workflows, software_workflow | accepted |
-| MOD-15 | Extract pages, drawings and tables | Source geometry, assembly and asset manifests | PKG-03 | | Python, external converters | pdf2md, drawing_extract, reporting | retiring |
-| MOD-16 | Examine source extracts and equations | Review displays, flags, human decisions and their links to extracts | PKG-03 | MOD-15 | Python, browser | source_audit, equation_audit | retiring |
-| MOD-18 | Derive DOMAIN and estimate material | Domain partition, aggregation, coverage and estimate exports | PKG-03 | MOD-02 | Python, shell | aggregation, decomp, domain_extract, diagnostics, reporting, validation | retiring |
-| MOD-17 | Index and retrieve source material | Source database, snapshots and research packets | PKG-03 | MOD-15, MOD-16, MOD-18 | Python | source_catalog, retrieval | retiring |
-| MOD-21 | Operate the earlier review lifecycle | Old control-file transitions and amendment procedures | PKG-03 | MOD-02 | zsh, Python | scaffolding, validation, query, review, coordination | retiring |
-| MOD-19 | Produce DBM publications | Assembly, concordance and source supersession | PKG-03 | MOD-18, MOD-21 | Python | publication | retiring |
-| MOD-20 | Evaluate a project under the former procedures | Historical inventory and scoring inputs | PKG-03 | MOD-01, MOD-02, MOD-21 | Python, shell | evaluation | retiring |
+| MOD-13 | Archive. Build and examine a complete edition. | Git object selection, member comparison, modes and integrity | PKG-05 | | Python, Git | tools/release | accepted |
+| MOD-14 | Hosted verification. Run the short and full routes and report failure. | Event, run and failure handling across the hosting boundary | PKG-03 | MOD-01, MOD-06, MOD-08, MOD-09, MOD-12 | Actions, shell, Python | .github/workflows, tools/software_workflow | accepted |
+| MOD-22 | Method comparison. Relate a variation to an identified baseline and candidate. | Correspondences, coverage and differences across versions | PKG-03 | MOD-06, MOD-07 | Python | tools/workflow_runtime (target) | accepted |
+| MOD-24 | Optional T3 Code host, [source 7d83e0c](https://github.com/pingdotgg/t3code/blob/7d83e0cad934e53da313b1e4e410695d9706669d/docs/user/workflows.md). | External loading, execution, step storage and replay | PKG-03 | | T3 Code server | External to the Library | external |
+| MOD-23 | Amendment workflow. Coordinate read-only examinations on the selected host. | Version binding, obligations, wait and resumption decisions, partial returns | PKG-03 | MOD-06, MOD-07, MOD-24 | TypeScript on the selected server | TBD under Q6 outside watched and discovery roots | accepted |
@@ -400,2 +392,6 @@ checks select paths and suites, with consequence judged by effect.
-`DependsOn` gives direct reliance on a decision or contract, including
-stored formats. Two current differences matter to this allocation.
+Within `tools/validation`, use MOD-02 for contract recognition,
+MOD-03 for locality checks, MOD-04 for decomposition and setup comparisons,
+MOD-05 for semantic artifacts, MOD-06 for package and role metadata,
+and MOD-08 for repository and disclosure checks. In `tools/scaffolding`,
+MOD-03 covers current preparation, historical inspection and the retained
+snapshot helpers.
@@ -403,18 +399,5 @@ stored formats. Two current differences matter to this allocation.
-- **Local identity.** The [locality helper](../../tools/scaffolding/current_locality.py)
-  uses the [declaration parser](../../tools/deliverables/cli.py), as
-  do the setup checks. For scope identity it parses YAML separately.
-  An inline comment on the package ID passed the locality check but
-  failed [scope validation](../../tools/scope_of_work/common.py).
-  MOD-03 should use MOD-02's interpretation of the common identity fields.
-  Keep preparation, authored identity and full contract checks distinct.
-- **Method identity.** MOD-06 validates a proposed package. MOD-07
-  reads the selected source under one declared root. The generator
-  rejects duplicate roles and an omitted role list in a companion.
-  The resolver can admit both for TASK. Preserve the documented
-  [legacy reading](../../tools/workflow_runtime/README.md) for omission.
-  Give shared eligibility decisions one definition and compare the two
-  readers with explicit compatibility cases, including duplicates, before
-  changing either. A host combining origins still needs its own trial (I5).
-  Removing only the matrix builder from navigation while leaving the package
-  present fails generation yet allows direct resolution, even without an
-  index. Q4 must cover both routes.
+In `tools/software_workflow`, MOD-14 handles hosted events and MOD-09 handles
+selection and command profiles, including the runner and profile at the
+top of `tools/`. DEL-03-04 also maintains the standalone JSON and
+generated-file comparisons here. Under IF-16 a completed JSON comparison
+can report differences, and manifest verification covers only listed paths.
@@ -422,12 +405,9 @@ stored formats. Two current differences matter to this allocation.
-An archive transports the tree as bytes. A test runner transports commands.
-Neither defines the contents it transports. The nightly route reaches the
-other tools through tests and the routing profile. Changing any such input
-requires exercising its caller. Before withdrawing suppliers, account for their
-remaining readers. The [source database](https://github.com/sgttomas/chirality-library/blob/2fb826235e1d7c859f2498bc3f6e21c31214a7b0/tools/source_catalog/build_source_database.py)
-reads page text, audit sidecars and DOMAIN ledger fields. The
-[equation correction](https://github.com/sgttomas/chirality-library/blob/2fb826235e1d7c859f2498bc3f6e21c31214a7b0/tools/equation_audit/process_flagged.py)
-calls PDF assembly and cleanup. The [structure audit](https://github.com/sgttomas/chirality-library/blob/2fb826235e1d7c859f2498bc3f6e21c31214a7b0/tools/evaluation/audit_structure.py)
-reads lifecycle controls and the [dependency audit](https://github.com/sgttomas/chirality-library/blob/2fb826235e1d7c859f2498bc3f6e21c31214a7b0/tools/evaluation/audit_dependencies.py)
-calls the native query. Withdraw callers first or together with their
-dedicated inputs. Preserve the native query, historical inspection and
-reviewed material. These are present dependencies until withdrawal.
+In `workflows/data-app-spec/`, MOD-10 projects schemas and MOD-11 checks
+instances. MOD-06 inventories their package contents and validates metadata.
+Keep MOD-10 and MOD-11 at their current roots for the transition.
+Identify the formats and tools as required resources or checked
+prerequisites of the new skill. Do not strand a directory that earlier
+readers treat as a package. Verify the discovery, design, freeze,
+relocation and direct test routes before changing any package entry.
+Any later relocation needs Q5 reconciliation of all callers, including
+the routing profile and the data-application declarations.
@@ -435,5 +415,6 @@ reviewed material. These are present dependencies until withdrawal.
-Hosted verification compiles the manual renderer and the nightly route
-installs its dependencies. Keep both checks when retiring publication
-tools. DBM publication reads DOMAIN inputs for the section map and the
-cumulative supersession map from coordination. Account for these inputs
-through the last publication use before withdrawing either supplier.
+`DependsOn` includes reliance on shared input contracts. Keep the scope
+identity reading consistent across preparation and validation. Preserve
+the distinction between a prepared folder, a matching authored identity
+and a valid contract. A method source, its generated description, and
+the single-root resolver must agree on the selected identity. Exercise
+a combining reader separately to check precedence across origins.
@@ -441,8 +422,15 @@ through the last publication use before withdrawing either supplier.
-**Present departure from dependency order (Q2).** The separate readiness
-helper under MOD-13 schedules tests at `tools/coordination` (MOD-21) in
-its Python and full profiles. That path is relative to the repository
-being checked. The Library archive builder does not invoke it. Before
-retiring MOD-21, DEL-05-01 must establish where those profiles are used
-and verify a supported route for any surviving use. DEL-03-05 must keep
-the affected operation until its caller is reconciled or withdrawn.
-Exercise both the plan and the receiving repository's check where used.
+MOD-06 owns the package decision for generation and direct selection.
+A converted Library skill explicitly states eligibility and the expected
+restrictions, including any deliberate omissions. Verify against the
+identified source or a trusted binding available at selection. A package
+cannot justify a missing part by its own absence. If the binding is
+unavailable, permit inspection but withhold the affected selection.
+Preserve legitimate defaults for identified earlier forms and distinguish
+independently supplied local skills. Test direct selection without an
+index. MOD-07 reuses that decision and applies
+the role, method, host and brief conditions together. MOD-22 compares
+identified inputs and the IF-12 results for each applicable use. It
+cannot reconstruct delivery or enforcement from file hashes. MOD-23
+uses identified method sources and resolution evidence, with an
+authorized participant carrying them where needed. It never grants
+access or embeds a second version of the closure inquiry.
@@ -450,11 +438,15 @@ Exercise both the plan and the receiving repository's check where used.
-**Q2 also covers residual operations.** For example, test the
-[manual metadata check](../../tools/publication/test_render_manual_metadata.py)
-under MOD-12 even if its neighbours in MOD-19 disappear. The separate
-[readiness helper](../../tools/release/README.md#check_release_readinesspy),
-optional telemetry in `workflow_runtime`, profile helpers and tools with
-uses outside their apparent family retain their present standing pending
-a check of actual reliance. DEL-03-04 examines verification uses and
-DEL-05-01 publication uses. DEL-03-05 establishes the last use before
-removal. Bring a surviving use outside these boundaries to its owner
-and correct the structure before withdrawal. No dormant operation
-becomes an offering through this map.
+For MOD-24 the steward checks the chosen host contract and changes
+of reference version. The [tag v0.1.17](https://github.com/pingdotgg/t3code/tree/v0.1.17)
+points to `7d83e0c`. The [server](https://github.com/pingdotgg/t3code/blob/7d83e0cad934e53da313b1e4e410695d9706669d/apps/server/package.json)
+and [desktop](https://github.com/pingdotgg/t3code/blob/7d83e0cad934e53da313b1e4e410695d9706669d/apps/desktop/package.json) manifests there say
+0.1.16. Record the actual build and permitted server for a trial.
+A tag alone establishes no installed behaviour. The host owner decides access and execution.
+Ordinary skills require neither MOD-23 nor MOD-24. The target
+locations are design boundaries, not evidence of installed software.
+
+Hosted verification compiles the manual renderer. The nightly route
+installs its dependencies. Keep the [manual metadata test](../../tools/publication/test_render_manual_metadata.py)
+with that use. The [readiness helper](../../tools/release/README.md#check_release_readinesspy)
+runs the `python` and `all` profiles against a receiving repository and
+needs its coordination tests there. It does not supply the Library's
+archive verification.
@@ -465,3 +457 @@ All entries describe the intended treatment. A single definer answers for each c
-read it. Retiring rows name the defining sources at the reference revision.
-DEL-03-05 is responsible for withdrawal.
-`in step` binds to the named counterpart. `versioned` preserves earlier
+read it. `in step` binds to the named counterpart. `versioned` preserves earlier
@@ -483,5 +473,5 @@ cannot supply a passing comparison.
-| IF-09 | MOD-06 | stored format | `agents/registry.json` and role descriptors | Identity, authority limits, explicit eligibility and role text agree | DEL-03-03 | versioned | accepted |
-| IF-10 | MOD-06 | extension point | Workflow, skill and resource packages, `execution.json` | Check identities, metadata, eligible roles, command restrictions, contained resources and historical skill formats | DEL-03-03 | in step with package authoring | accepted |
-| IF-11 | MOD-06 | stored format | Catalog, schema and generated index | Stable source, qualified names and discovery rules. Regenerate from sources. Keep the preserved lenses outside active discovery under Q4. | DEL-03-03 | versioned | accepted |
-| IF-12 | MOD-07 | command line | Brief, policy, resolver JSON, selected sources and digests | Reject wrong origin, missing resource and retired package. Respect restrictions. Host retains enforcement. | DEL-03-03 | in step with IF-09 to IF-11 | accepted |
-| IF-13 | MOD-07 | cross-repository | Selection across project, user and bundled origins | Expose collisions. Malformed higher priority blocks fallback. Test the combining reader separately. | DEL-03-03 | in step with the discovery contract | accepted |
+| IF-09 | MOD-06 | stored format | `agents/registry.json` and role descriptors | Identity, explicit eligibility, authority limits and role text agree. Discovery grants no assignment. | DEL-03-03 | versioned | accepted |
+| IF-10 | MOD-06 | extension point | Agent Skills, readable predecessors, resources and execution companions | Validate origin, metadata, containment and prerequisites. Require explicit eligibility and expected tool and command limits for converted sources. Distinguish legitimate earlier omissions from lost limits. Reject unverified conversions for selection. Preserve earlier skill formats. Never grant pre-approval. | DEL-03-03 | in step with package authoring and the identified Agent Skills specification | accepted |
+| IF-11 | MOD-06 | stored format | Catalog, schema and generated index | Regenerate from sources. Preserve origin, root, kind, name and discovery rules. Distinguish editions, variations and related expressions. Keep preserved lenses outside active selection. | DEL-03-03 | versioned | accepted |
+| IF-12 | MOD-07 | command line | Brief, policy, resolver JSON, selected sources and digests | Use the IF-10 decision even without an index. Retain original selections, order and bindings. Reject wrong origins, missing resources and retired names. Return effective limits without executing. Keep legacy selections inert. Hosts enforce effects. | DEL-03-03 | in step with IF-09 to IF-11 | accepted |
+| IF-13 | MOD-07 | cross-repository | Selection across project, user and bundled origins | Expose qualified collisions. Malformed higher priority blocks fallback. Keep drafts private. Distinguish selection, delivery and actual enforcement. Exercise the combining reader separately. | DEL-03-03 | in step with the discovery contract | accepted |
@@ -497,7 +487,3 @@ cannot supply a passing comparison.
-| IF-23 | MOD-15 | stored format | Extracted pages, drawings and assets | Recover earlier manifests and the unchanged campaign brief | `workflows/pdf2md/CONTRACT.md` | frozen | retiring |
-| IF-24 | MOD-16 | stored format | Review pages, sidecars and decisions | Keep human judgments with their holder and identifiable inputs | `workflows/equation-audit/CONTRACT.md` | frozen | retiring |
-| IF-25 | MOD-17 | stored format | Source database, index and research material | Inspect readers and retention before withdrawing the producing route | `tools/retrieval/README.md` | frozen | retiring |
-| IF-26 | MOD-18 | stored format | DOMAIN records, coverage and estimate exports | Historical inspection survives the end of creation | `workflows/domain-decomp/resources/contract.md` | frozen | retiring |
-| IF-27 | MOD-19 | stored format | DBM sections and concordance material | Recover prior outputs without impairing working memorandum preparation | `workflows/dbm-publish/CONTRACT.md` | frozen | retiring |
-| IF-28 | MOD-20 | process | Project evaluation commands and reports | Reconcile Root references and preserve transfer evidence. No successor report is required. | `workflows/evaluation-protocol/resources/contract.md` | frozen | retiring |
-| IF-29 | MOD-21 | stored format | Earlier lifecycle controls and amendment inputs | Preserve committed decisions and live readers before ending old writes | `workflows/project-setup-retained/resources/contract.md` | frozen | retiring |
+| IF-30 | MOD-22 | command line | Identified earlier source when available, variation, proposed source and comparison result | Report resource and effective policy differences, missing mappings, failures and coverage separately. Never advance recorded adoption. | DEL-03-03 | versioned | accepted |
+| IF-32 | MOD-24 | extension point | Reference server contract for loading and running definitions | Identify the server, feature state, version, evaluation on save, step replay and effects. Support needs a check on the permitted host. | [T3 Code at 7d83e0c](https://github.com/pingdotgg/t3code/blob/7d83e0cad934e53da313b1e4e410695d9706669d/docs/user/workflows.md) | in step with the pinned host version | exists |
+| IF-31 | MOD-23 | cross-repository | Versioned definition, accepted amendment references and examination return | Inspect without evaluation. Bind the run, authority, inputs and effects. Recheck current evidence after waits. Protect private material. Report unresolved obligations without closing or writing the project. | DEL-03-06 | versioned | accepted |
@@ -519 +505 @@ writing a method alone puts no code in a Module.
-| DEL-03-03 | MOD-06 defines, MOD-06 changes, MOD-07 defines, MOD-07 changes |
+| DEL-03-03 | MOD-06 defines, MOD-06 changes, MOD-07 defines, MOD-07 changes, MOD-22 defines, MOD-22 adds |
@@ -521 +507,2 @@ writing a method alone puts no code in a Module.
-| DEL-03-05 | MOD-09 removes (standalone repository discovery), MOD-15 removes, MOD-16 removes, MOD-17 removes, MOD-18 removes, MOD-19 removes, MOD-20 removes, MOD-21 removes |
+| DEL-03-05 | none remaining (withdrawal allocation in the earlier structure) |
+| DEL-03-06 | MOD-23 defines, MOD-23 adds |
@@ -526,0 +514 @@ writing a method alone puts no code in a Module.
+| DEL-05-04 | none |
@@ -529,0 +518 @@ writing a method alone puts no code in a Module.
+| DEL-06-04 | none |
@@ -540 +529,20 @@ writing a method alone puts no code in a Module.
-| MOD-09, two deliverables in one package | order: DEL-03-04 > DEL-03-05 | Establish that the selector, its shared profile and registered commands work without repository discovery. Withdraw only the dedicated command with its references. Repeat the selection comparison. |
+| MOD-09, withdrawal comparison | order: DEL-03-04 > DEL-03-05 | Compare retained selection and registered commands before and after removing standalone discovery. Keep the shared profile and callers. |
+
+The first order applies to production navigation. DEL-01-01 can supply
+a trial catalog before that edit. DEL-03-03 tries it on copies with
+the generator and resolver. DEL-05-01 obtains the applicable reader
+comparisons at that candidate. Recheck the assembled sources after
+the navigation change. The second order concerns only the earlier
+withdrawal. Neither order serializes all work on the two contributions.
+
+For the 21 conversions, use **one integration branch**. Method owners
+can prepare and exercise isolated inputs in parallel. Agent 0 combines
+the selected sources once per candidate under DEL-05-04. DEL-03-03
+owns the single index rebuild from those sources. Land the generator
+and the paired empty and populated tests before or with the first
+populated selection. The [earlier assertion](https://github.com/sgttomas/chirality-library/blob/e1383cab8a19a9ee3c243aa925ac6d2a80a4f410/tools/validation/test_workflow_catalog.py#L95-L110)
+requires zero skills. Keep that examination on its own basis. A
+successful metadata check alone cannot protect the nightly suite.
+DEL-03-04 checks routing before relying on it. Repeat affected reader
+comparisons at every affected change and on the assembled bytes,
+including after overlap on a high-consequence interface.
@@ -542 +549,0 @@ writing a method alone puts no code in a Module.
-The orders concern the stated edits. An early experiment can use copies.
@@ -555,2 +562,2 @@ Hold an incompatible change for a supported path or adapter.
-  DEL-04-01, DEL-06-03 and DEL-05-01. Remove obsolete skill directions
-  from the historical table without erasing the recovery references.
+  DEL-04-01, DEL-06-03 and DEL-05-01. Preserve the recovery references
+  when a historical entry changes.
@@ -569,0 +577,15 @@ Hold an incompatible change for a supported path or adapter.
+- **New methods and checks.** Each method owner writes their own content
+  against IF-10. DEL-03-03 integrates schema and resolver changes and the
+  shared discovery fixture. A new method that needs catalog edits goes
+  through the navigation order above. Try a second package and a changed
+  default. DEL-03-04 owns common routing. Check new roots and extensions
+  for missed tests and publication risks before relying on that route.
+- **Workflow and comparison.** DEL-03-06 writes the definition. DEL-06-03
+  supplies the inquiry and checks its meaning in use. DEL-05-01 checks
+  the comparison against an adaptation and examines an extracted edition
+  without loading code. Keep raw resolver context, paths and private
+  material outside the run journal unless specifically permitted.
+  Protect IF-21 unchanged. At a version change,
+  recheck all affected uses of IF-10 to IF-13, IF-30 to IF-32 and any
+  earlier run that still needs its resources.
+
@@ -572 +594 @@ Hold an incompatible change for a supported path or adapter.
-Use [V1–V7 and the comparison in use](../../docs/PRD.md#6-how-to-examine-the-result)
+Use [V1–V10 and the comparison in use](../../docs/PRD.md#6-how-to-examine-the-result)
@@ -576,2 +598,6 @@ during work. **At decision** identifies the observation still needed for
-the particular claim. The earlier evidence in section 6 supplies starting
-cases only.
+the particular claim. Earlier cases are starting points only.
+For every method under SOW-0081, include a repeatable package and
+eligibility check with the owner's examination below. At decision,
+apply V8 to the earlier working case, including the required tools and
+any judgment the change may have hidden. Use V4 for intended changes
+in conduct. Give V10 a stale second expression to find.
@@ -581,2 +607,2 @@ cases only.
-| DEL-01-01 | Follow a question from the entry through a real reference and a missing one. | V1. A new reader of an extracted edition finds the right source, origin and limits without Git. |
-| DEL-02-01 | Try a contribution and an interrupted change under the prior instructions. | V4, V5. Another authorized maintainer identifies authority, custody, checks and next action before retrying. Compare a behavioural revision blind on a failure and a working case. |
+| DEL-01-01 | Follow a stated question and an unexpected situation into an identified source. Withhold a resource. | V1 and V10. A new reader of an extracted edition finds the method and limits without Git, including a use outside the original categories. |
+| DEL-02-01 | Inspect a private draft before registration. Try a contribution and an interrupted change under the preceding instructions. | V4, V5 and V10. Test authority, recovery and the choice of expression. Compare a behavioural revision blind on a failure and a working case. |
@@ -587 +613 @@ cases only.
-| DEL-03-03 | Rebuild an index with no bundled skills, supply a local one, try a missing resource, stale index and wrong origin. | V1, V5. Exercise a combining reader with collisions and malformed higher priority. Try both Q4 routes, direct resolution and discovery, and historical skill checks. |
+| DEL-03-03 | Test local selection with zero and with populated bundled skills. Try an omitted companion, an unbound target, wrong origin, changed resource and stale index. | V1, V5 and V8. Check combining readers, collisions and malformed priority. Test preserved, retired and earlier identities. Compare two or three sources, including a gap and zero coverage. |
@@ -590 +616,2 @@ cases only.
-| DEL-04-01 | Compare a change with its authority, affected localities and declarations. | V4. An actual correction reaches the dependent use. Check each resulting edit and each authorized no-change case against the ruling. |
+| DEL-03-06 | Read the definition without loading it. Trace a fixed request, missing input and interrupted step on paper. Leave execution unverified until Q6 permits it. | Under Q6 test V8 on the enabled host using IF-12 and IF-13. For V9 exercise the version, scope and recovery cases with the actual host globals. Try a changed source across a wait, replay, refusal, cancellation, disconnected server and uncertain external effect. Inspect retained data, independent routing, unfinished obligations and absence of project writes. |
+| DEL-04-01 | Compare a change with its authority, related expressions, localities, pointers and needs. | V4 and V10. Check the three additions after setup, each actual correction and authorized no-change case, including unchanged callers and the route back to the source. |
@@ -593 +620 @@ cases only.
-| DEL-05-01 | Compare a selection with its basis, then limit and fail the comparison. Check rendered correspondence. | V6. Exercise the actual candidate archive, extraction, notices, adapter or hold and independently chosen adoptions. Apply named-reader checks at change time too. |
+| DEL-05-01 | Compare an adaptation with and without its earlier source. Limit and fail the comparison. Check rendered correspondence. | V6 and V8. Verify archive integrity, inactive receipt, extraction, notices, deliberate variations and refusal. Exercise each affected maintained reader or fixture at the change. Hold incompatibility for a supported path or adapter. |
@@ -594,0 +622 @@ cases only.
+| DEL-05-04 | Account for the 21 methods against identified sources, coverage, local differences and open holds. | V5, V6, V8 and V9. Try the complete selection in a clean extraction. Check caller continuity, no activation and recovery. Trace each loss to a disposition and repeat checks after assembly. |
@@ -597 +625,2 @@ cases only.
-| DEL-06-03 | Form a locality without the preparation skill. Try the old empty-needs inference and read-only orientation. | V4, V5. Exercise an actual amendment. An independent closure check detects an accepted but unapplied consequence beyond the diff. |
+| DEL-06-03 | Form a locality without the retired preparation skill. Try the empty-needs inference, read-only orientation and a closure inquiry without the runtime. | V4, V5 and V9. Obtain an independent comparison on the same accepted amendment with and without execution. Detect an outstanding use beyond the diff and compare omissions, costs and the next action. |
+| DEL-06-04 | Compare one real difficulty with current guidance, a private variation and a counterexample. | V4 and V10. Examine each of the six cases. Seek an uncoached trial of changed conduct. Agree the grounds and destination of each retained change or explain why it is declined. |
@@ -601 +630 @@ cases only.
-| DEL-08-02 | Rehearse the comparison with public material and check equivalent conditions. | I3. Examine fresh work and a later use with willing participants. Report costs, rival explanations, missing observations and who gained or lost a choice. |
+| DEL-08-02 | Rehearse the comparison on public material and check equivalent conditions. | I3 and V10. Examine fresh work and later use separately from authorship. Take costs, rival explanations, absent observations and the combined V1 through V10 evidence to the owner. |
@@ -609 +638,5 @@ carriers are DEL-01-01, DEL-02-01, DEL-04-01, DEL-06-01 and DEL-05-01.
-Agent 0 brings the combined observations, gaps and costs to the owner.
+For the added comparisons in section 4 these carriers draw on
+DEL-03-03 and DEL-05-04 for V8, DEL-03-06 for the V8 host check and
+V9 execution, DEL-06-03 for V9's independent comparison, and DEL-04-01,
+DEL-06-04 and DEL-08-02 for V10. Agent 0 brings the combined observations,
+gaps and costs to the owner.
@@ -613 +646,2 @@ Agent 0 brings the combined observations, gaps and costs to the owner.
-Agent 0 can show the first result **before withdrawing a single package**.
+Keep the order comparison from the preceding division as an independent
+test of what reached the recipient (V2).
@@ -636 +670 @@ The separate V3 path can start with the [well design](../../workflows/data-app-s
-At the reference revision its trace is complete, yet the design checker
+At the earlier `2fb8262` revision its trace is complete, yet the design checker
@@ -640,2 +674 @@ case. Run the standalone [design mutations](../../workflows/data-app-spec/tools/
-directly. The routing profile does not invoke their
-script. Also try a normative file outside the closure root. The
+directly. Verify actual routing separately from that direct invocation. Also try a normative file outside the closure root. The
@@ -660 +693 @@ The cheap comparisons above cannot stand in for them.
-## 9. What changes and when
+### First use of a skill across a change
@@ -662,5 +695,28 @@ The cheap comparisons above cannot stand in for them.
-**Amendment SCA-20261214-LIBRARY-SUCCESSOR.** [PR 87](https://github.com/sgttomas/chirality-library/pull/87)
-carries the decisions and reviewed revisions. The accepted requirements
-and [Group 1 manifest](successor/checkpoint_snapshots/GROUP1-20261214T063535Z/ACCEPTED_MANIFEST.csv)
-bound this amendment. The [current amendment procedure](../../workflows/scope-change/resources/current-project.md)
-governs propagation. No PRD edit is proposed.
+Agent 0 and an independent examiner can first demonstrate a bounded
+result with a copy of `scope-change` and `audit-scope-closure`, their
+prior sources and the inputs needed to follow one accepted action.
+An examiner should be able to find a use outside the diff, try an
+adaptation privately and choose the original again in a fresh session.
+Check discovery, selected content, observable delivery and actual
+authority separately. Keep the role and resource failures observable.
+This partial result requires no workflow server. It does require the
+applicable reader comparison before changing a consumed representation.
+
+When Q6 allows, DEL-03-06 exercises a separately authorized run using
+the same basis. Pause, change an input at its existing path and resume.
+The examiner must be able to distinguish an earlier observation from
+current evidence and return an incomplete examination without project
+edits. Test whether an old `Workflow:` selection can start code with
+Workflows enabled. DEL-03-06 owns this V8 check. On a permitted host,
+try both bare and source-qualified `Workflow: scope-change` and
+`Workflow: project-setup-retained` against the resolution cases from
+DEL-03-03. The retained name reaches its instructions or a recovery
+explanation. The retired name fails as unknown. Neither starts a
+program. Leave the host result open without Q6 authority.
+
+DEL-06-03 arranges the independent V9
+comparison, including refusals and cost, on a real accepted amendment.
+The existing method remains available to examine this transition even
+if the optional run never starts. V9 remains unverified without the run.
+
+## 9. What changes and when
@@ -670,52 +726,12 @@ governs propagation. No PRD edit is proposed.
-1. Keep the names, numbers and disciplines of PKG-01 through PKG-05.
-   Replace the earlier descriptions with section 8. Add PKG-06 through
-   PKG-08. Retain all eight prior deliverable identities and their parents.
-   Add DEL-02-03, DEL-03-03 through DEL-03-05, DEL-04-03, DEL-05-03 and
-   every entry in the three new packages. The register gives the exact
-   new boundaries and artifact kinds. The owner corrected the transition
-   identifier to DEL-05-03_offering-transition. DEL-05-02 remains reserved
-   for the [removed publication candidate](https://github.com/sgttomas/chirality-library/blob/2fb826235e1d7c859f2498bc3f6e21c31214a7b0/execution/_Decomposition/PROJECT_DECOMP.md#10-owner-decisions-translated-correspondence-and-open-matters).
-   No existing locality is renumbered, merged or deleted.
-2. Replace the predecessor's objective and scope tables with sections
-   4 and 5 and the two companion files. Keep D1–D4. Relative to the
-   [preceding ledger](https://github.com/sgttomas/chirality-library/blob/2fb826235e1d7c859f2498bc3f6e21c31214a7b0/execution/_Decomposition/PROJECT_DECOMP.md#4-scope-ledger-reconciled-to-the-owner-direction),
-   all 35 earlier items retain their package homes. Remove the production
-   links for SOW-0034 and SOW-0035. The remaining links and new supporting
-   contributions are explicit in the ledger. The 45 additional items,
-   four additional objectives, product structure and examinations extend
-   the earlier allocation. None confers acceptance of an implementation.
-3. The working decomposition edits are the three files in
-   `execution/_Decomposition/successor/`. Under the current DEL-03-01,
-   classify these declarative registers, their snapshot inputs and
-   destination paths in [the local test profile](../../tools/tools-test-routing.json)
-   and exercise the classifications and unknown fallback in
-   [its tests](../../tools/software_workflow/test_tools_test_routing.py).
-   These supporting edits keep the existing structural route and required
-   checks. On approval, freeze the three decomposition files
-   with the decision, manifest and handoff under that directory's
-   `checkpoint_snapshots/` and set its `_LATEST_GROUP2.md`. Keep all
-   earlier snapshots and live pointers intact.
-4. For Group 3, Agent 0 prepares the independently examined version in
-   the same candidate area. Incorporate the decisions, audit findings,
-   corrected standing and exact links for the destination. Bind the
-   predecessor links to `2fb8262` so they cannot turn into self-references.
-   Preserve the section 8 anchor used by the existing entry. Present the
-   reviewed destination text and any outstanding exceptions before
-   changing the accepted basis.
-5. Only on final acceptance, freeze Group 3 in the same series, set
-   `successor/_LATEST_ACCEPTED.md`, install the reviewed three files at
-   `execution/_Decomposition/` and update its `_LATEST_ACCEPTED.md` to the
-   new evidence and predecessor recovery. Remove only the three superseded
-   working copies in `successor/`. Check installed bytes against the reviewed
-   destination, links, manifest, coverage and the entry. Earlier formation
-   pointers and the original amendment records retain their historical
-   subjects. No additional publication or setup is part of this edit.
-6. With that change of basis, Agent 0 and the maintainer of DEL-02-03
-   reconcile the sentence about the Library in [thesis §4.3.6](../../docs/thesis/04_architecture.md#436-product-structure-beside-the-work-breakdown)
-   and the [glossary](../../docs/thesis/glossary.md) entry for product
-   structure. Both currently say the Library has none. Attribute that
-   fact to the preceding allocation. Point to the successor's executable
-   parts and distinguish their accepted design from what setup has
-   actually installed. Include those two passage changes in the Group 3
-   examination and conditional writes. Check both against the installed
-   basis and preserve the earlier editions and their citations.
+[PR #98](https://github.com/sgttomas/chirality-library/pull/98) binds the decisions and the permitted changes to
+this document, the two registers and the maintained structure. SOW-0003,
+SOW-0007, SOW-0044, SOW-0051, SOW-0065, SOW-0068, SOW-0071, SOW-0079
+and SOW-0080 retain their identities and homes. SOW-0081 to SOW-0087
+extend the ledger. Keep all other rows. DEL-03-06, DEL-05-04 and
+DEL-06-04 are the three additions. Keep DEL-05-02 reserved.
+
+The [earlier amendment](https://github.com/sgttomas/chirality-library/blob/e1383cab8a19a9ee3c243aa925ac6d2a80a4f410/execution/_Decomposition/PROJECT_DECOMP.md#9-what-changes-and-when) governs its own
+implementation and outstanding obligations, including the formation,
+withdrawals, end of legacy creation, historical readers, prior
+transfer and protected evidence. Keep its scopes and judgments at
+their own basis. No new withdrawal follows from this change.
@@ -725,51 +741,9 @@ governs propagation. No PRD edit is proposed.
-For the eight earlier scopes, resolve old cards and section references
-against the [previous allocation](https://github.com/sgttomas/chirality-library/blob/2fb826235e1d7c859f2498bc3f6e21c31214a7b0/execution/_Decomposition/PROJECT_DECOMP.md)
-until revised. A new entry in the register may have no locality yet.
-Use the register for the allocation and check the actual files for setup.
-
-Agent 0 routes the following work to the named local owners under
-[current setup](../../workflows/project-setup/resources/current-project.md).
-For each of the eight entries below use `scope-of-work` in `REVISE` mode.
-The later writes for a locality are its `ScopeOfWork.md` and
-`deliverable.yaml` only. Align basis, objective and scope references with
-the registers, then revise the named outputs, boundaries, checks and
-uses. Keep the earlier criteria in force until their authorized revisions
-take effect. Retain every unaffected protection. Distinguish the earlier
-O, R and A citations from the new LIB and V references.
-
-| Existing owner | Change to carry, together with the protections in section 6 |
-| --- | --- |
-| DEL-01-01 | Retain OUT-001 to OUT-003 and AC-001 to AC-007. Direct CLM-003 to the earlier case or the Program account as appropriate. Split query and selection needs. Bind the unknown generator to DEL-03-03 when its scope supports the use. Distinguish proposed work from actual locality links. |
-| DEL-02-01 | Carry role meanings, metadata and method authorship, review and custody. Transfer reusable scope authoring and amendment guidance to DEL-06-03 while keeping how to revise a method here. Bind index and metadata checks to DEL-03-03. Preserve CLM-003 and the custody cases. |
-| DEL-02-02 | Bound OUT-001 and OUT-002 to the identified case and affected readings. Keep external history explicit, AC-001 through AC-004 and the professional and adoption limits. Refer new architecture claims to DEL-02-03. |
-| DEL-03-01 | Retain declarations, queries, localities, semantic and comparison checks. Transfer resolver behaviour, guide and associated fixtures to DEL-03-03 and verification foundations to DEL-03-04 with relevant paths, checks, interface needs and usage obligations. Remove only the obsolete adherence-format need. Amend CLM-002, OUT-003, REQ-001 and AC-001 as below. Keep AC-002 through AC-007 protections on their respective operations. |
-| DEL-03-02 | Replace the obsolete production attribution in OUT-004 and OUT-005 with SOW-0026 and the I4 boundary. Replace CLM-006's present retention assertion with retention at the transfer revision and the coordinated withdrawal. Preserve REQ-010 to REQ-012 and AC-007 and AC-008. Map the current recovery passage in the tool registry. |
-| DEL-04-01 | Preserve the seven founding localities in OUT-003 and AC-003 as historical subjects. Examine the selected successor localities, needs and actual change separately. Retain the bounded method and its invocation in setup, with the reusable setup route in DEL-06-03. Refer whole coverage to DEL-04-03. |
-| DEL-04-02 | Replace the stale SOW-0034 assignment with the exclusion, carry the new formation under OUT-001 and AC-001 and preserve every accepted basis. Retain the reflective role passages, book, application and qualifications. |
-| DEL-05-01 | Retain all five outputs and AC-001 through AC-009. Bind the unknown public scan to DEL-03-04. Preserve external history, earlier editions, the rendering checks and REQ-002 on each affected interface even with zero selected qualification claims. |
-
-Use `INIT` for the 13 new entries only where a contract is absent. Form
-the numeric localities without writing blank scopes. Each owner authors
-real needs after the scope exists using `dependency-extract`. Transfer
-paths and checks with their uses, including the in-workflow tools and
-publication sources. Take each of the existing 61 needs to its actual
-reader. Keep distinct triggers, unknowns, technical holds and custody.
-Replace I1 bindings only where the new supplier's scope warrants them.
-The two orders in Allocation require distinct needs. DEL-01-01 needs
-the tested representation from DEL-03-03 for a catalog edit. DEL-03-05
-needs evidence from DEL-03-04 that the surviving commands will still
-work when repository discovery goes. Check all changed localities,
-references, coverage and orders, query their neighbours and follow
-actual consequences with an independent `audit-scope-closure`. Compare
-the IDs read with the full selection. The checker can skip a pair
-whose receiving declaration is missing. Phase hints name occasions,
-so the checker cannot infer a numeric sequence from them. A successful
-query cannot resolve I2 through I5.
-
-At setup place the accepted Product Structure, Interface Register and
-Allocation in `execution/PRODUCT_STRUCTURE.md`. DEL-04-02 carries the
-formation basis. DEL-01-01 names the maintained file beside the
-decomposition in the development entry. Preserve accepted evidence,
-record settled roots and examine changed interfaces through the standing
-review. Any change of steward returns to the owner. These entry and
-structure edits are deferred to setup.
+Use the [accepted amendment route](https://github.com/sgttomas/chirality-library/blob/e1383cab8a19a9ee3c243aa925ac6d2a80a4f410/workflows/project-setup/resources/current-project.md#accepted-scope-amendments).
+Initialize the three additions. Revise only the parts of existing
+contracts named in the accepted propagation plan, verifying the prior
+valid texts before revision. Each owner checks the resulting contract,
+then updates the consumer's actual input conditions and pointers. Keep
+separate uses and technical holds visible. DEL-04-01 checks the whole
+allocation, both declared orders, all affected callers and actual use.
+Commission closure from someone independent of authoring and application.
+A change to the decision basis returns to the owner.
@@ -779,51 +753,16 @@ structure edits are deferred to setup.
-- **Current preparation.** DEL-06-03 takes the useful preparation guidance
-  into setup, including the difference between an empty needs list and
-  a decision that nothing is needed. Give software activation a bounded
-  read-only orientation without executing discovered code or inferring
-  permission. Keep independent closure and remove the older lifecycle
-  procedures from both change methods. Test retained callers without the
-  skill, the old parent or the optional orientation method before removal.
-  Replace setup's `audit-dep-closure` call with the bounded query and
-  the interpretation in DEL-06-01. Follow the old setup reference into
-  scope authoring. Include the references to `review` in scope authoring
-  and reconciliation.
-  DEL-04-03 must repair the latter before or with withdrawal, even though
-  the whole-Library trial follows reduction.
-- **Creation.** DEL-03-01 first substitutes refusal without writes for
-  the legacy creation requirement and its matching criterion. Apply the
-  new examination to both empty and occupied destinations, comparing
-  directories and file bytes. Only then change behaviour. Keep `--current`
-  explicit, check repeated calls, including empty files, and preserve
-  historical readers, including earlier skill checks at DEL-03-03.
-  Preserve independent historical fixtures before removing their creator.
-  The [reader tests](../../tools/scaffolding/test_scaffold.py)
-  currently call that creator. Show equivalent identity, malformed-input
-  and preservation coverage on fixed older kits. Retain the snapshot
-  checks in the same suite.
-  A failed check between the decision and implementation is an open
-  departure. No conversion follows from a read.
-- **Authority and evidence.** Before evaluation retirement DEL-03-05 and
-  Agent 0 verify Root's own reconciliation of the earlier reference
-  against [the transfer state](https://github.com/sgttomas/chirality-library/tree/a5357795a0def7b0ee4ae69e45903285807718db).
-  Preserve the earlier evaluator at `a000e2f4` separately. No need for a
-  shared format survives. Before removing PDF tools compare the campaign
-  brief byte for byte, establish custody of reviewed equations and verify
-  access to prior evidence. Preserve snapshot and pointer helpers while
-  any accepted route, including this one, uses them.
-- **Selection.** DEL-03-05 applies Q2 to each operation and the Q4
-  decision to the catalog and lens move. Compare with the 70 starting workflow
-  identities. Retain the 21 above and preserve `semantic-matrix-build`,
-  `lens-register` and `semantic-lensing` together with their resources,
-  algebra and tools outside active setup. Retire precisely the other 46
-  and the five bundled skills. Exercise actual callers, including teaching
-  references and historical retrieval, in the same change. A historical
-  citation needs the relevant edition. A current instruction needs a
-  working step. DEL-05-01 supplies the change-specific consumer comparison.
-- **Learning.** DEL-06-02 takes the order questions from this division
-  into the common-method trial. DEL-04-03 tries the revised reconciliation
-  on the reduced Library, following retained paths back to commitments,
-  including ones no change query found. DEL-05-03 checks the combined
-  result against the selection and repairs. DEL-08-02 needs a willing
-  practitioner and agent, permission to use their evidence, a recipient
-  and comparable subsequent work. Preserve the difference between no
-  participant, no discernible benefit and evidence against a practice.
+| When relying on a result | Who needs what, and when to repeat the examination |
+| --- | --- |
+| Existing duties | Preserve the [earlier conditions](https://github.com/sgttomas/chirality-library/blob/e1383cab8a19a9ee3c243aa925ac6d2a80a4f410/execution/_Decomposition/PROJECT_DECOMP.md#conditions-for-implementation), including refusal without writes, the distinction between no declared needs and readiness, custody of reviewed evidence, I4 and independent closure. Test any continuing use affected by a move. |
+| Selection | DEL-02-01 supplies the intended eligibility and authoring decisions. DEL-01-01 can provide sample descriptions without changing navigation. DEL-03-03 tries two independent additions and both valid and lost companion cases on copies. Compare the old and new readings under IF-09 to IF-13 before production edits. Recheck after regeneration. |
+| Adaptation | DEL-05-01 supplies an identified earlier source, variation and candidate for IF-30. A constructed example lets DEL-03-03 test missing correspondences first. Exercise the actual comparison on a permitted adaptation before relying on adoption guidance. Changed source, roles, tools or defaults reopen comparisons. |
+| Package conversion | Each of the ten owners needs a working predecessor, the accepted form, accessible resources and a case the earlier method handled. Account for changes of judgment. Test historical and current uses, links, effects and affected readers before relying on the replacement. No automatic redistribution to a host. |
+| Executable route | DEL-06-03 can supply a fixed accepted example and the closure inquiry before either skill is converted. DEL-03-06 can test against those inputs and the pinned host contract. DEL-03-04 must establish the check route before execution evidence is relied on. Only a permitted T3 Code server with the required globals can establish the live result. Recheck actual runs and recovery after a host, input, policy or definition change. Preserve unfinished runs or expose the hold. |
+| Combined selection | DEL-05-04 needs the individual V8 comparisons, DEL-03-06's uninstalled definition, DEL-03-04's disclosure checks and DEL-05-01's extraction and reader results. Check inert receipt without evaluation. Claims about live triggers require Q6 authorization and host observations from DEL-03-06. Recheck coverage, disclosure and recovery whenever an assembled file changes. A prepared copy is insufficient evidence of a published edition. |
+| Trials and validation | DEL-06-04 needs permitted cases and practitioner direction, including the decision whether App offers its work. DEL-08-02 needs the I3 participants, later use and clearance. Examine a failed transfer as well as a useful one. Keep the separate application outside this allocation. |
+
+Apply the existing change-specific consumer protection under LIB-10 even
+without a release claim. Test the actual reader or maintained fixtures
+at an identified revision against the exact candidate. No consumer has
+agreed to change its edition through this amendment. Keep unaffected
+work moving. The owner retains decisions about commitments, checks,
+risk, explicit holds, acceptance and release.
@@ -833 +772 @@ structure edits are deferred to setup.
-| Field | Final allocation |
+| Field | Amended allocation |
@@ -835,9 +774,9 @@ structure edits are deferred to setup.
-| Revision | 2026-12-14, SCA-20261214-LIBRARY-SUCCESSOR, Group 3 on the [corrected Group 2 basis](successor/_LATEST_GROUP2.md) |
-| ScopeItemCount | 80 comprising 70 IN, nine OUT and one TBD. All 13 requirements and V1–V7 have in-scope references. |
-| PackageCount and DeliverableCount | Eight flat packages. 21 deliverables including eight prior identities and 13 additions. Two of the additions end with the transition. |
-| ObjectiveCount and UnmappedObjectives | Nine objectives, zero unmapped. |
-| UnassignedScopeItems and ScopeItemsWithoutDeliverableMapping | Zero without a home, zero IN without a deliverable. Ten boundaries have a home only. |
-| ContextEnvelopeCounts | Two S, three M, 16 L and zero XL. Each L is worked by its stated case or operation, with the integration examination retained. No separate context register. |
-| ModuleCount and InterfaceCount | 21 modules, 29 interfaces including seven retiring boundaries. Zero ModulesWithoutSteward and zero InterfacesWithoutOneDefiner. |
-| ContendedModules | MOD-06 and MOD-09, both treated in Allocation. Zero ContendedModulesWithoutTreatment. |
-| OpenIssuesByType | Two product questions Q2 and Q3, three evidence questions I2, I3 and I5, one coordination question I4. Q1, Q4 and I1 are settled. |
+| Revision | SCA-20261221-LIBRARY-METHODS at the revision identified in [the amendment decisions](https://github.com/sgttomas/chirality-library/pull/98) |
+| ScopeItemCount | 87 comprising 76 IN, ten OUT and one TBD. All 18 requirements and V1 through V10 have in-scope references. |
+| PackageCount and DeliverableCount | Eight packages, 24 deliverables. Three new identities. DEL-05-04 and DEL-06-04 end at their dispositions. |
+| ObjectiveCount and UnmappedObjectives | Nine objectives and zero unmapped. The objective carriers above retain the checks, including the new examinations. |
+| UnassignedScopeItems and ScopeItemsWithoutDeliverableMapping | Zero without a package, zero IN without a deliverable. Eleven have a home only. |
+| ContextEnvelopeCounts | Two S, three M, 19 L and zero XL. Use the named operation or case for each L. Preserve the combined examination with the integration owner. |
+| ModuleCount and InterfaceCount | 16 Library modules plus one external reference. 25 interfaces including the reference host contract. Zero modules without steward or builder where required, zero interfaces without a single definer. |
+| ContendedModules | MOD-06 has a production edit order. The MOD-09 order applies only to the earlier withdrawal. No untreated contention. |
+| OpenIssuesByType | Q2, Q3 and Q5 through Q9 are open. I2, I3, I4 and I5 remain conditional on their particular uses. Q1, Q4 and I1 retain the earlier decisions. |
@@ -854,2 +793 @@ under LIB-10. Until then, leave combined behaviour unverified.
-handoff to setup. Q2 still constrains the transition. Q3 authorizes
-no further interface. I2 through I5 limit the stated uses. This division
+handoff to setup. Keep the [open choices](#7-open-issues) with their owners. This division
```

## Maintained map

```diff
diff --git a/execution/PRODUCT_STRUCTURE.md b/execution/PRODUCT_STRUCTURE.md
index d0a0ef7f3b84fe07e6e97a2102718801ea14ddc2..86f3d522aec8610da776eb46ebbd635f2ded0488 100644
--- a/execution/PRODUCT_STRUCTURE.md
+++ b/execution/PRODUCT_STRUCTURE.md
@@ -23,2 +23,9 @@ software that reads it.
-The rows describe the maintained tools. The standing `accepted` identifies
-the design baseline. Verify the actual operation before relying on it.
+This is the full map for a product with several independently invoked
+tools. Read `accepted` as a design decision, including unbuilt work.
+`external` assigns responsibility for checking a reference version only.
+The changes to MOD-06, MOD-07 and IF-09 through IF-13, and additions
+MOD-22, MOD-23, IF-30 and IF-31, are target obligations. Compare
+[the preceding contracts](https://github.com/sgttomas/chirality-library/blob/e1383cab8a19a9ee3c243aa925ac6d2a80a4f410/execution/PRODUCT_STRUCTURE.md#interface-register) and the actual
+code when assessing an earlier use. Keep unmet targets visible.
+Use the [decision on the amendment](https://github.com/sgttomas/chirality-library/pull/98)
+before relying on the new allocation. Verify behaviour at the version in use.
@@ -42,2 +49,2 @@ checks select paths and suites, with consequence judged by effect.
-| MOD-06 | Method descriptions. Validate roles and packages and produce the index. | Metadata parsing, eligibility, containment and navigation rules | PKG-03 | | Python | tools/validation, workflows, agents | accepted |
-| MOD-07 | Selection. Resolve a declared origin, brief and resources. | Reference normalization and intersection of restrictions | PKG-03 | MOD-06 | Python | tools/workflow_runtime | accepted |
+| MOD-06 | Method descriptions. Validate roles, skill packages and earlier forms and generate the index. | Source identity, package completeness, eligibility, containment and navigation rules | PKG-03 | | Python | tools/validation, workflows, agents. New distribution roots subject to Q5. | accepted |
+| MOD-07 | Selection. Resolve a declared origin, brief, policy and resources. | Reference normalization, compatibility decisions and restriction intersection | PKG-03 | MOD-06 | Python | tools/workflow_runtime | accepted |
@@ -50,0 +58,3 @@ checks select paths and suites, with consequence judged by effect.
+| MOD-22 | Method comparison. Relate a variation to an identified baseline and candidate. | Correspondences, coverage and differences across versions | PKG-03 | MOD-06, MOD-07 | Python | tools/workflow_runtime (target) | accepted |
+| MOD-24 | Optional T3 Code host, [source 7d83e0c](https://github.com/pingdotgg/t3code/blob/7d83e0cad934e53da313b1e4e410695d9706669d/docs/user/workflows.md). | External loading, execution, step storage and replay | PKG-03 | | T3 Code server | External to the Library | external |
+| MOD-23 | Amendment workflow. Coordinate read-only examinations on the selected host. | Version binding, obligations, wait and resumption decisions, partial returns | PKG-03 | MOD-06, MOD-07, MOD-24 | TypeScript on the selected server | TBD under Q6 outside watched and discovery roots | accepted |
@@ -66 +76,8 @@ In `workflows/data-app-spec/`, MOD-10 projects schemas and MOD-11 checks
-instances. MOD-06 reads their package metadata only.
+instances. MOD-06 inventories their package contents and validates metadata.
+Keep MOD-10 and MOD-11 at their current roots for the transition.
+Identify the formats and tools as required resources or checked
+prerequisites of the new skill. Do not strand a directory that earlier
+readers treat as a package. Verify the discovery, design, freeze,
+relocation and direct test routes before changing any package entry.
+Any later relocation needs Q5 reconciliation of all callers, including
+the routing profile and the data-application declarations.
@@ -74,0 +92,25 @@ a combining reader separately to check precedence across origins.
+MOD-06 owns the package decision for generation and direct selection.
+A converted Library skill explicitly states eligibility and the expected
+restrictions, including any deliberate omissions. Verify against the
+identified source or a trusted binding available at selection. A package
+cannot justify a missing part by its own absence. If the binding is
+unavailable, permit inspection but withhold the affected selection.
+Preserve legitimate defaults for identified earlier forms and distinguish
+independently supplied local skills. Test direct selection without an
+index. MOD-07 reuses that decision and applies
+the role, method, host and brief conditions together. MOD-22 compares
+identified inputs and the IF-12 results for each applicable use. It
+cannot reconstruct delivery or enforcement from file hashes. MOD-23
+uses identified method sources and resolution evidence, with an
+authorized participant carrying them where needed. It never grants
+access or embeds a second version of the closure inquiry.
+
+For MOD-24 the steward checks the chosen host contract and changes
+of reference version. The [tag v0.1.17](https://github.com/pingdotgg/t3code/tree/v0.1.17)
+points to `7d83e0c`. The [server](https://github.com/pingdotgg/t3code/blob/7d83e0cad934e53da313b1e4e410695d9706669d/apps/server/package.json)
+and [desktop](https://github.com/pingdotgg/t3code/blob/7d83e0cad934e53da313b1e4e410695d9706669d/apps/desktop/package.json) manifests there say
+0.1.16. Record the actual build and permitted server for a trial.
+A tag alone establishes no installed behaviour. The host owner decides access and execution.
+Ordinary skills require neither MOD-23 nor MOD-24. The target
+locations are design boundaries, not evidence of installed software.
+
@@ -101,5 +143,5 @@ cannot supply a passing comparison.
-| IF-09 | MOD-06 | stored format | `agents/registry.json` and role descriptors | Identity, authority limits, explicit eligibility and role text agree | DEL-03-03 | versioned | accepted |
-| IF-10 | MOD-06 | extension point | Workflow, skill and resource packages, `execution.json` | Check identities, metadata, eligible roles, command restrictions, contained resources and historical skill formats | DEL-03-03 | in step with package authoring | accepted |
-| IF-11 | MOD-06 | stored format | Catalog, schema and generated index | Stable source, qualified names and discovery rules. Regenerate from sources. Keep the preserved lenses outside active discovery under Q4. | DEL-03-03 | versioned | accepted |
-| IF-12 | MOD-07 | command line | Brief, policy, resolver JSON, selected sources and digests | Reject wrong origin, missing resource and retired package. Respect restrictions. Host retains enforcement. | DEL-03-03 | in step with IF-09 to IF-11 | accepted |
-| IF-13 | MOD-07 | cross-repository | Selection across project, user and bundled origins | Expose collisions. Malformed higher priority blocks fallback. Test the combining reader separately. | DEL-03-03 | in step with the discovery contract | accepted |
+| IF-09 | MOD-06 | stored format | `agents/registry.json` and role descriptors | Identity, explicit eligibility, authority limits and role text agree. Discovery grants no assignment. | DEL-03-03 | versioned | accepted |
+| IF-10 | MOD-06 | extension point | Agent Skills, readable predecessors, resources and execution companions | Validate origin, metadata, containment and prerequisites. Require explicit eligibility and expected tool and command limits for converted sources. Distinguish legitimate earlier omissions from lost limits. Reject unverified conversions for selection. Preserve earlier skill formats. Never grant pre-approval. | DEL-03-03 | in step with package authoring and the identified Agent Skills specification | accepted |
+| IF-11 | MOD-06 | stored format | Catalog, schema and generated index | Regenerate from sources. Preserve origin, root, kind, name and discovery rules. Distinguish editions, variations and related expressions. Keep preserved lenses outside active selection. | DEL-03-03 | versioned | accepted |
+| IF-12 | MOD-07 | command line | Brief, policy, resolver JSON, selected sources and digests | Use the IF-10 decision even without an index. Retain original selections, order and bindings. Reject wrong origins, missing resources and retired names. Return effective limits without executing. Keep legacy selections inert. Hosts enforce effects. | DEL-03-03 | in step with IF-09 to IF-11 | accepted |
+| IF-13 | MOD-07 | cross-repository | Selection across project, user and bundled origins | Expose qualified collisions. Malformed higher priority blocks fallback. Keep drafts private. Distinguish selection, delivery and actual enforcement. Exercise the combining reader separately. | DEL-03-03 | in step with the discovery contract | accepted |
@@ -114,0 +157,3 @@ cannot supply a passing comparison.
+| IF-30 | MOD-22 | command line | Identified earlier source when available, variation, proposed source and comparison result | Report resource and effective policy differences, missing mappings, failures and coverage separately. Never advance recorded adoption. | DEL-03-03 | versioned | accepted |
+| IF-32 | MOD-24 | extension point | Reference server contract for loading and running definitions | Identify the server, feature state, version, evaluation on save, step replay and effects. Support needs a check on the permitted host. | [T3 Code at 7d83e0c](https://github.com/pingdotgg/t3code/blob/7d83e0cad934e53da313b1e4e410695d9706669d/docs/user/workflows.md) | in step with the pinned host version | exists |
+| IF-31 | MOD-23 | cross-repository | Versioned definition, accepted amendment references and examination return | Inspect without evaluation. Bind the run, authority, inputs and effects. Recheck current evidence after waits. Protect private material. Report unresolved obligations without closing or writing the project. | DEL-03-06 | versioned | accepted |
@@ -130 +175 @@ writing a method alone puts no code in a Module.
-| DEL-03-03 | MOD-06 defines, MOD-06 changes, MOD-07 defines, MOD-07 changes |
+| DEL-03-03 | MOD-06 defines, MOD-06 changes, MOD-07 defines, MOD-07 changes, MOD-22 defines, MOD-22 adds |
@@ -132,0 +178 @@ writing a method alone puts no code in a Module.
+| DEL-03-06 | MOD-23 defines, MOD-23 adds |
@@ -137,0 +184 @@ writing a method alone puts no code in a Module.
+| DEL-05-04 | none |
@@ -140,0 +188 @@ writing a method alone puts no code in a Module.
+| DEL-06-04 | none |
@@ -153 +201,19 @@ writing a method alone puts no code in a Module.
-The orders concern the stated edits. An early experiment can use copies.
+The first order applies to production navigation. DEL-01-01 can supply
+a trial catalog before that edit. DEL-03-03 tries it on copies with
+the generator and resolver. DEL-05-01 obtains the applicable reader
+comparisons at that candidate. Recheck the assembled sources after
+the navigation change. The second order concerns only the earlier
+withdrawal. Neither order serializes all work on the two contributions.
+
+For the 21 conversions, use **one integration branch**. Method owners
+can prepare and exercise isolated inputs in parallel. Agent 0 combines
+the selected sources once per candidate under DEL-05-04. DEL-03-03
+owns the single index rebuild from those sources. Land the generator
+and the paired empty and populated tests before or with the first
+populated selection. The [earlier assertion](https://github.com/sgttomas/chirality-library/blob/e1383cab8a19a9ee3c243aa925ac6d2a80a4f410/tools/validation/test_workflow_catalog.py#L95-L110)
+requires zero skills. Keep that examination on its own basis. A
+successful metadata check alone cannot protect the nightly suite.
+DEL-03-04 checks routing before relying on it. Repeat affected reader
+comparisons at every affected change and on the assembled bytes,
+including after overlap on a high-consequence interface.
+
@@ -179,0 +246,15 @@ Hold an incompatible change for a supported path or adapter.
+
+- **New methods and checks.** Each method owner writes their own content
+  against IF-10. DEL-03-03 integrates schema and resolver changes and the
+  shared discovery fixture. A new method that needs catalog edits goes
+  through the navigation order above. Try a second package and a changed
+  default. DEL-03-04 owns common routing. Check new roots and extensions
+  for missed tests and publication risks before relying on that route.
+- **Workflow and comparison.** DEL-03-06 writes the definition. DEL-06-03
+  supplies the inquiry and checks its meaning in use. DEL-05-01 checks
+  the comparison against an adaptation and examines an extracted edition
+  without loading code. Keep raw resolver context, paths and private
+  material outside the run journal unless specifically permitted.
+  Protect IF-21 unchanged. At a version change,
+  recheck all affected uses of IF-10 to IF-13, IF-30 to IF-32 and any
+  earlier run that still needs its resources.
```
