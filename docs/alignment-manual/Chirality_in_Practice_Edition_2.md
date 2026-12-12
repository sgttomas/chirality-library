---
name: alignment-manual-chirality-in-practice-edition-2
description: Chirality in Practice.
metadata:
  kind: explanation
  surface: reference
---
# Chirality in Practice

**Extending Human Capability with Agents**

Second edition

Ryan Tufts

## Authorship and the character of this book

This book develops the reflective side of Chirality. It continues the argument of [Purpose, Participation, and Judgment](../thesis/README.md) through an examination of work. It asks how an undertaking gets its direction, how contributions become usable together, and how experience can change the means that the next undertaking uses. Agents help with interpretation, comparison, drafting and examination. The author decides the intended meaning and which text to accept and publish. The account uses an impersonal voice, and a constructed case is not testimony about the author's experience.

People and agents can use the book as material for thought and criticism. The commitments and selected instructions of their own undertaking remain the basis for execution. An explanation can disagree with an instruction, and the disagreement can matter. But the explanation does not automatically replace the instruction.

The account distinguishes the author's commitments, interpretations of documented experience, and proposals for how practice could develop. Agreement with the thesis gives conceptual grounding. It is not independent empirical confirmation. A plausible arrangement can remain a design hypothesis, even when particular cases support some of its relationships.

The cases rest on different grounds. The account of the App in chapter 4 draws on published descriptions of earlier work. Chapter 9 examines the concentrated Root library undertaking. Chapters 10 and 11 contain constructed examples. The more recent cases draw on the Engine's development records, the requirements and proposed examinations for the SWBPIPE rebuild, and an illustration from Project Init. None of these descriptions qualifies a product for use.

An agent reading with a project team can begin with a decision the team has to make. What would the team need to see to change its mind? A case in this book may suggest where to look. The team can then compare the case with its own work, including the conditions under which the comparison breaks down.

The distinctions in this book are selective. A chapter can make one relationship easier to see and leave out something that matters in another situation. So agreement with a description is different from an adequate understanding of the work. The contents invite inquiry. They are not a checklist of every question that can arise.

## This edition

This revision of the second edition follows the work of forming a product, dividing the work and preparing the conditions under which people and agents can carry it out. Chapters 3 to 7 examine the Library's software methods through engineering examples. Chapter 12 considers what can be learned when the people and agents who use a method also take part in changing it. The account of current practice draws on [Chirality Library 3.8.0](https://github.com/sgttomas/chirality-library/releases/tag/library-v3.8.0). The dated cases keep their own sources.

In the records of the undertaking before November 5, 2026, “Root” names the work now held by the Library. Chapter 9 and references to that case keep the period name. Today Root is the separate project that examines how agents contribute to work across projects.

The first edition remains in this repository's history, for example at the published Library edition tagged `library-v3.5.2`, at `docs/alignment-manual/Chirality_in_Practice_Edition_1.md`. The [manual index](README.md#chirality-in-practice) says where the published first edition is retained.

## Contents

1. [A wider undertaking](#wider-undertaking)
2. [Purpose, knowing and responsibility](#purpose-knowing)
3. [Commitments that support action](#commitments)
4. [Contributions and their relationships](#contributions)
5. [Ownership and coordination](#ownership)
6. [What evidence can carry](#evidence)
7. [Change, continuity and delivery](#continuity)
8. [After completion](#after-completion)
9. [A library learning from its own work](#library-case)
10. [A constructed document-review undertaking](#document-case)
11. [Two constructed contrasts](#contrasts)
12. [Reflection across undertakings](#reflection)
13. [Distinctions used in this book](#vocabulary)

<a id="wider-undertaking"></a>

## 1. A wider undertaking

A lead engineer has a proposal to finish. The schedule runs past the client's date. Could piping stress work begin earlier, and what would have to be known for the result to be worth using?

In the [Project Init demonstration](https://chirality.ai/#example), overlapping the work brings the forecast from Week 13.4 to Week 12 at an additional engineering fee of $4,800. The process engineers would have to confirm suction conditions by the end of Week 3 instead of Week 5. The figures are synthetic. Can the engineers make that commitment, and what part of the stress work would have to be repeated if the conditions changed?

If the lead sees only the revised finish and fee, the natural question is whether 1.4 weeks is worth $4,800. With the condition beside them, the lead has a reason to take the proposal to the process engineers before making the offer. What somebody chose to show on that screen has changed who needs to take part in the decision.

Chirality's projects meet in decisions of this kind. The Library holds shared methods. The Engine provides the means for applications to work with agents. The App brings workflows into a conversation. Project Init illustrates proposal work for engineering, procurement and construction projects. SWBPIPE concerns piping design and stress analysis. Root examines how the work with agents is carried out. Each project has its own commitments and chooses which shared means to use.

One view treats a library as a supplier of files. That view describes an important operational relationship. A consumer needs identifiable material, its resources and a way to assess changes. But the view is an incomplete account of how these projects relate. People can question and change shared methods through the work of producing actual results. A project can reveal a defect in a method, a misleading explanation, or a useful possibility that the library's authors did not expect.

The [thesis introduction](../thesis/INTRODUCTION.md#one-undertaking-three-perspectives) describes a mainly normative emphasis in the shared methods that the Library holds, an operative emphasis in App and an evaluative emphasis in the engineering product. These are emphases, not exclusive allocations. All three of those projects involve purposes, action and examination. So a difficulty in a project that receives a shared claim can qualify that claim. The difficulty is not merely a failure to follow it.

The library gives form to part of that understanding. A role expresses a contribution. A workflow offers a way to carry work through. A tool performs an operation, and people can examine the meaning and limits of that operation. Publications develop arguments and cases that do not reduce comfortably to short operational instructions. These forms have different uses, and how they relate matters more than whether they follow one document pattern.

The thesis uses *chirality* to name the gap between information that can be externalized and accountable knowing. An artifact that people can inspect can support a person's understanding and commitment. It does not become identical with them. In practice, the gap appears, for example, when a person receives work from an agent: an explanation, a calculation, a proposed change or a product. The person can examine and correct that work. But receipt of the work does not settle what the person knows or will stand behind.

The term does not claim that every distinction in the architecture has a chiral structure. It names one particular difficulty in purposeful work. Roles, source identities and examination matter because they help people live with that difficulty. Their resemblance to a metaphor is not the reason.

This account leaves room for the projects to disagree. A numerical tool and a document editor need different forms of assurance. An arrangement that reduces interruption in library maintenance can be unsuitable for an operation with irreversible consequences. A shared practice becomes more useful when it can explain those differences. Uniform instructions alone cannot show that one arrangement serves every use.

## 2. Purpose, knowing and responsibility

<a id="purpose-knowing"></a>

### An activity that must become possible

A request often names an implementation before its purpose is clear. “Build a review panel” can mean that a person needs to do three things. The person needs to tell proposed text from accepted text, understand the consequence of an edit, and reject a proposal without losing work. A panel is one possible means to make those activities possible. The existence of a panel would be weak evidence that they had become possible.

This distinction changes the inquiry. Questions about visibility, rejection, recovery and the consequences of error can change the design before much code exists. They can also show that an existing interface already supports the activity. Purpose gives work a direction and leaves room to reconsider a mechanism.

Purpose does not make an undertaking unlimited. A useful improvement can stay outside the work that is currently authorized. Otherwise each discovery becomes another condition for completion, and an agent that appears diligent can keep a useful result from its recipient. The tension is between responsiveness to experience and fidelity to the commitment. It is not a tension between curiosity and obedience.

### Reckoning and judgment

The thesis separates the agent's **reckoning** from the person's **judgment**. Reckoning includes investigation, interpretation, inference, planning, criticism, checking and adaptive action. The distinction does not reduce an agent to mechanical calculation. It concerns how capable contribution relates to the person's situated engagement with what matters and with what they will stand behind.

Judgment is present when a person forms the question, recognizes consequences, accepts some uncertainty and changes direction. It is not limited to a signature at the end. A person can authorize substantial autonomous work and still keep responsibility for the commitments and reliance involved. A demand for new approval of each ordinary operation would confuse accountability with direct performance.

To attribute a decision to someone does not by itself establish accountability. A meaningful attribution has a subject and conditions: which result, which purpose, which authority, and what the person actually decided. Permission to investigate, selection of a design, acceptance of a product and authorization to release it have different consequences. A generic approval label can hide those differences.

### Information and situated understanding

People can record, transmit and compare information. In the thesis's usage, knowing is a situated achievement of a knower. Knowing can be mistaken, incomplete or revised. A source record and a successful check can support understanding. They do not transfer that understanding intact to another person.

The same information can matter differently in different circumstances. A test result can answer an implementation question and leave the intended user's practical concern untouched. A distinction that is obvious to a specialist can be absent from an agent's current context. The thesis calls attention to this openness through configurational multiplicity: a representation does not exhaust what people can understand from the work.

This openness does not make every interpretation equally well grounded. Instead, it creates a need to explain how the source, the inference and the intended use relate. Confidence, repetition and agreement among agents cannot supply a missing relationship by themselves.

### Four connected perspectives

Ontology, epistemology, praxeology and axiology are four ways to examine the same undertaking. Ontology asks what exists in the undertaking, how it is represented, and how those things relate. Epistemology asks what can be known, and what supports or limits a claim. Praxeology asks how intended work becomes action and usable results. Axiology asks what matters, to whom, and what consequences the work has.

People can confuse a proposed change with an accepted requirement, an artifact with the condition it represents, or a passing check with a permitted use. These confusions concern what the work contains. They also affect evidence, action and value. For example, when a record treats an approval field as an actual human act, it changes both the claim and the responsibility that it attributes to a person.

The thesis describes these perspectives as [mutually corrective](../thesis/03_philosophical_framework.md#34-mutually-corrective-perspectives). Purpose helps determine which uncertainty matters. Evidence can expose a flawed category or intended use. The cost of a control can change how people carry out examination. If participants turn the four questions into four compulsory reports, those relationships can stay untouched. Whether the perspectives are adequate remains open to reflection, through the work they help participants understand and do.

## 3. Commitments that support action

<a id="commitments"></a>

### Enough basis for the next work

An undertaking needs a basis that lets participants act without inventing missing commitments. Intended users, required outcomes, constraints, interfaces and unresolved matters can take different forms. A substantial software product can need a product requirements document (PRD) and specialist companions. A bounded repair can need the person's direction and the current requirements that the repair affects.

The form is adequate when it supports the decisions and coordination at hand. A new session does not by itself create a need for a new project definition. But an informal request can leave consequential questions open. The question is what dependent work will assume, not whether a preferred template exists.

A behavioral commitment differs from its implementation. Recovery of the accepted document after an interrupted save can remain an obligation while the transaction mechanism changes. But a particular algorithm can also be an explicit adopted commitment. The amount of detail does not show whether a statement is incidental or governing. Its standing comes from the actual decision and context.

### What a successor owes its users

In the proposal example, suppose a team asks for a comparison screen like the one in an earlier program. The earlier screen shows two finish dates. An estimator recalls that the first date came from an approved plan, while a project engineer remembers comparing two working alternatives. Those activities can look identical on a screen. They call for different answers when somebody edits the plan and opens the comparison again.

The Library offers two ways into this conversation. The team can [develop the requirements](../../workflows/software-prd/WORKFLOW.md) from the intended use and the sources supplied. When the purpose is to learn from a product being replaced, the team can [examine the existing product](../../workflows/reverse-engineer-software/WORKFLOW.md) to decide what a successor should retain, change or leave behind. An agent can follow a real comparison through saving, editing and reopening. It may discover a useful behavior that nobody wrote down, or find that the earlier program never did what the team remembers. The investigation can also end with an account of what was found.

When the work is to produce a PRD, both routes give the person two distinct decisions. At checkpoint A the question is whether the proposed direction and the basis for writing are right. At checkpoint B the person has the complete, independently examined text, with its open questions and proposed limits. Which parts of this particular revision may the next work rely on? Agreement to investigate comparisons leaves open whether the program must reproduce an earlier comparison exactly, recalculate it on today's inputs, or support both. An observation about the old program binds the successor only if the accepted requirements carry it forward.

The [SWBPIPE requirements for the rebuild](https://github.com/sgttomas/SWBPIPE/blob/17a512f77c61319cc9ba611a4dcde509c9678da4/docs/PRD.md) make a precise choice about inheritance. The owner and Agent 0 wrote the requirements afresh. Conditions CON-01 and CON-02 distinguish preserving specified results of the earlier frame solver from comparing results with values obtained independently of the product code. If both versions made the same mistake, the first comparison could succeed. The second gives the engineer a different ground for questioning the result. The requirements say what the rebuild must demonstrate. Its performance remains a question for examination.

A concise PRD can carry a demanding commitment. What the engineer must be able to do belongs where the person can judge it. The exact form in which two parts exchange a result can often be defined once in the code or in the technical contract their interface identifies. Copying that definition into the PRD gives a later change two places to leave the reader with different answers.

### Different kinds of statement

A commitment governs work through an applicable decision or source. An assumption gives a provisional basis for reasoning. A proposal is a candidate choice. An observation tells what occurred under identified conditions. These distinctions stay important after the work is authorized.

A person can authorize a prototype that assumes an operating range. That authorization permits the experiment. It does not prove the range or make it a product promise. A requirement such as “handle large documents efficiently” can hide unresolved values behind definite language. If someone fills in those values only to complete a document, an unknown becomes an invented commitment.

Uncertainty can stay local. An open question about a visual detail need not stop a persistence test. An open question about a coordinate convention can invalidate every dependent numerical result. One “blocked” label for the whole project hides that difference. A useful account tells which action depends on which remaining condition.

### The work of a source

Each source supports particular claims. An interview can support an account of a difficulty that a user reported, while a test supports an observed behavior. A publication can explain a method without proof that its implementation works on a particular platform. Recency is not a universal rule to resolve a conflict between sources.

Extraction adds another relationship. A trustworthy original can produce an inaccurate transcription: a missing unit, a changed symbol or a flattened diagram. The authority of the source and the fidelity of the derivative need different grounds. An exact hash can establish content identity. It cannot establish that someone understood the identified content correctly.

A conflict can come from different subjects, editions or meanings, or from a real disagreement that nobody has resolved. The difference matters. A record can accurately hold a historical requirement and a current proposal while neither is the current commitment. If an agent chooses whichever statement is easier to implement, it suppresses the question instead of resolving it.

### A decision that can be considered

A reserved decision is easier to make when its subject is concrete. A proposed text, a candidate interface or a comparison gives the person something to inspect, together with alternatives and their consequences. A request for approval before the useful choice is ready can move ordinary production back to the person.

The opposite failure occurs when someone treats permission to investigate as acceptance of future content. Both errors lose the actual decision. Continuity requires an understanding of what was authorized and what remains open. It does not require a repeated approval question each time work changes hands.

The Root undertaking made this distinction visible in its separate content decisions and gate decisions. The owner approved the revised maintenance and reflective guidance in PR #1785, before the later readiness and product decisions that chapter 9 describes. Each was an actual approval with a different subject. If the first approval had counted as acceptance of every later consequence, it would have erased the choices that the later work was meant to prepare.

A project basis can contain sections that are each sound but conflict as a whole. One section can promise recovery while another excludes the state that recovery needs. When someone follows one representative activity across the sections, the conflict can become visible. Structural checks help with representation. Substantive examination asks whether the assembled basis supports the intended result.

## 4. Contributions and their relationships

<a id="contributions"></a>

### Responsibility and representation

A deliverable is an intended contribution within an undertaking, with conditions and assigned responsibility. Its files, identifier and graph node represent that contribution. Their existence is not the same as production or fulfillment. A package groups related scope. An assignment identifies the work that a participant currently holds. These boundaries can have different sizes.

This distinction matters when a useful undertaking crosses several source files, or when one deliverable needs several contributions. Smaller records can improve ownership. But they can also split up the context that a participant needs to carry a result through repair and integration. A decomposition succeeds through the responsibilities it makes clear, not through the number of entries it creates.

A team making a comparison tool could divide its work into one assignment for storing estimates, one for calculating schedules and one for drawing the screen. All three could be finished while the lead engineer still had no way to tell which estimate went with which schedule. An alternative is to give someone responsibility for a comparison that remains intelligible when the project changes. That contribution reaches into all three parts of the product.

The Library's [software decomposition method](../../workflows/software-decomp/WORKFLOW.md) keeps two descriptions beside one another. Packages group responsibilities and deliverables divide the work. Modules divide the product according to decisions that can change separately or boundaries that calls must cross. Each Module has a steward package. An Interface states what another part can rely on and has one place that defines it. For a product with several Modules, the Allocation shows where each deliverable defines an Interface or adds, changes or removes part of the product. A contribution can use a calculation without changing the part that performs it.

The distinction makes two different difficulties visible. Two assignments may require changes to the same calculation, in which case their order or a common means of extending it matters. Or two people may each have implemented the same decision in a different place. They can work without getting in one another's way and still leave the screen and the exported proposal free to disagree.

Exclusion also has meaning. Work outside the present commitment can still affect the intended result and need an explicit disposition. “Out of scope” sets a boundary. It does not erase the consequence of that boundary.

### Can the work be examined in that order?

The first decision in decomposition concerns what the accepted basis asks for, including exclusions, unresolved matters and the objectives. The second concerns the proposed division of work and product, its coverage and how the result will be examined. The third concerns the whole after independent examination and repair. Responsibility for showing that each objective is met belongs somewhere in that division, even when the examination crosses several packages. An agent can draw the proposed structure long before a person has decided to adopt it.

Before the second decision the Library calls for [two readings of the proposal](../../workflows/software-decomp/resources/product-structure.md#examine-the-proposal-before-the-checkpoint), normally by someone who took no part in preparing it. The first starts at the end of each proposed contribution. If the comparison is to be examined by reopening an earlier estimate, what will there be to reopen at that point? A representative saved estimate might be enough to examine the reader. It could say nothing about whether the writer preserves the right one. The shortest useful path through the combined product might save one comparison, change one input and open the comparison again. The order of those actions in use need not be the order in which the parts are built.

The second reading, called depth, follows one function across the parts that perform it. Which part decides that a result is current? Which parts must preserve the identity of the calculation? Which merely display the answer? If the screen alone decides, an export made without opening the screen may present an old figure as current. Reading the other way, one part may decide both whether a figure is up to date and how to price a change. Would a change in the pricing rule really require a new way of identifying an old result?

A small observation can settle a large design question. In the [Engine investigation of December 4](https://github.com/sgttomas/chirality-engine/blob/71cca8f30e5b4326037264a2976c78d9a464aae0/execution/_Decomposition/DECOMPOSITION.md), two conversations on the same server each numbered their requests 0, 1, 2. A number alone could not identify a repeat. The [scope for handling those calls](https://github.com/sgttomas/chirality-engine/blob/e26787a2d1354b7ac0974eea6e5f3943a8d40bcd/execution/PKG-05/DEL-05-01/ScopeOfWork.md) pairs two observations in criterion AC-006. On the same tool server, the first request numbered 0 from each caller should go through. A repeat from the first caller should be refused. Either half alone would let a wrong implementation through.

The final audit adds another question. Does the proposed account agree with the parts already in use? A register can have a row for every deliverable while overlooking the program that reads a file about to move. Trying the proposed change against that reader can reveal what comparison of the registers cannot.

### A production contract

A production contract connects the intended contribution, the required outputs, the governing criteria, the relevant interfaces and the means of examination. It helps a producer understand what the recipient can use. It also helps the recipient assess what the producer supplied.

In the Root library undertaking recorded in 2026, `Work/` held reasoning and execution material. In the Library's [current setup](../../workflows/project-setup/resources/current-project.md), each deliverable has two files together. `ScopeOfWork.md` states what must be achieved, under what conditions and how it can be examined. Once the scope is understood, the consumer's `deliverable.yaml` states what it needs, from whom and when, and points to the relevant code and checks. The product, tests and reference data live where they are used. A folder with an identifier and an empty list of needs tells very little about readiness.

The difference between a scope and a lasting promise matters after delivery. The Engine work just described included moving code. A later developer need never repeat that move. The rule about two callers still has to hold when the next developer changes how requests arrive. In the Engine's [product structure](https://github.com/sgttomas/chirality-engine/blob/e26787a2d1354b7ac0974eea6e5f3943a8d40bcd/execution/PRODUCT_STRUCTURE.md), that one deliverable, DEL-05-01, reaches four Modules. The register names the Interface the other parts can rely on. The check can keep challenging the behavior long after the move has been forgotten.

A condition belongs together with the evidence that can examine it. A valid schema can still misrepresent the meaning of a source. A correctly rendered table can contain the wrong calculation. The chain from required contribution, through examination, to actual observation and permitted use has value even when it needs no separate table.

### Needs from the consumer's position

“Needs the persistence module” names a supplier but says little about suitability. “Needs atomic replacement that leaves the earlier accepted document recoverable on failure” identifies the condition that matters. The second form supports more useful reasoning about partial completion and alternative implementations.

A product relationship also differs from an execution prerequisite. Two components can exchange information in the final product and still be developed against a stable interface. A temporary fixture can constrain production and never appear in the shipped product. If every dependency becomes a finish-to-start gate between whole deliverables, both kinds of relationship become hard to see.

The consumer is in a good position to state its condition, because it bears the consequence of relying on the input. Participants can then examine supplier evidence against the actual use. A merged contribution can meet one consumer's condition and leave another consumer's condition open. Unknown suitability is a meaningful finding. It is not a defective status that someone must fill.

Writing down the need can change the division of work. In the SWBPIPE rebuild, a layout may arrive with a support that has yet to be defined. The proposed importer has to preserve it, the engineer has to see what needs attention, and the solver has to refuse to proceed as if the support were absent. A warning on the import screen alone would leave a second way of reaching the solver unexamined.

During [project setup](https://github.com/sgttomas/SWBPIPE/pull/741) the work on the solver's own admission check became a separate deliverable. The [importer's needs](https://github.com/sgttomas/SWBPIPE/blob/17a512f77c61319cc9ba611a4dcde509c9678da4/execution/PKG-09/DEL-09-04/deliverable.yaml) say when the check and the display of its findings must be available. All three contributions were assigned to the same phase. The importer could be developed alongside the others, but its examination could only finish when the others were ready. This is a decision about the work to be done. It leaves the actual demonstration to the people building the product.

### Graphs and cycles

A graph expresses selected relationships for a purpose. An acyclic graph can omit necessary conditions. A cyclic graph can accurately describe mutual design. An edge can be correct but too coarse to decide the next action.

A cycle can indicate coupled design, an overbroad contribution or an impossible order. Each interpretation calls for a different response. A defined interface can let two implementations proceed. One integration owner for coupled work can keep a relationship that should not be cut. If someone narrows an accepted requirement to get a cleaner graph, they change the commitment while they appear to repair a representation.

The [thesis's account of the App](../thesis/08_implementation.md#853-longitudinal-redevelopment-and-retained-learning) describes a change of direction on October 4, 2026. Work on rewording dependencies gave way to a group of contracts that had to be settled together and a working path through them. The [Library's account of the episode](https://github.com/sgttomas/chirality-library/blob/1d536c58b787db14d544783667e0fbe4d8c44cbd/execution/PKG-04/DEL-04-02/Work/ReflectiveBasis.md) identifies the agent's lessons at `34a83250a1`, the owner's direction at `24e9117b9c` and the ensuing changes to the guidance at `a8d835ad7b` and `0c45aba0e9`. These records belong to the earlier shared repository. The public accounts document the interpretation. Readers cannot independently check the underlying exchanges from those accounts alone.

The practical question is whether one contribution can be examined while the others are held still. Where none can, the coupled work needs someone to bring it together and a shared examination. Where a contribution merely lacks an input scheduled for later, a change in order may suffice. Rewording either relationship to remove a cycle could conceal the reason for it.

Tools can derive neighborhoods and potential impact from declarations. Their usefulness depends on the sources and limits that they show. A supplier file that is present is an observation about a path, not proof of suitability. Missing mappings remain possible. Local inquiry combines those observations with inspection of the relationships that matter to the actual action.

## 5. Ownership and coordination

<a id="ownership"></a>

### Contributions rather than staffing positions

Chirality names several contributions: continuity with the person, conception and design, implementation and integration, and bounded execution. Roles make these contributions available for discussion. They need not require a different agent for each kind of thinking.

In the Library's [project entry instructions](../../workflows/project-setup/resources/project-entry.md#the-common-passages), Agent 0 holds the whole project with the owner. A Type 1 agent holds an undertaking in its own thread alongside Agent 0. A Type 2 agent takes one bounded assignment from a parent, reports back to it and starts no agents. The distinction is useful when the owner changes direction. A contributor preparing one comparison needs to know how the change affects that comparison. Someone also has to see what it does to the estimate, the schedule and the proposal already before the client.

The same agent can follow a proposal through several revisions. An agent asked for an independent examination comes to the work afresh. A third contribution, a second opinion while a choice is still open, can change what is proposed in the first place. The Library calls this last contribution the Interlocutor. It is available to Agent 0 when the owner chooses it. Advice given in shaping a proposal cannot also serve as its independent review.

One person-facing agent can investigate, propose, implement and examine one coherent undertaking. Another owner becomes useful when a contribution benefits from sustained separate attention or independent preparation. Model capability is a further question. A difficult bounded review can need more reasoning than routine coordination. For a deterministic operation, a tool can be the better choice.

Contribution ownership means responsibility for carrying assigned work through examination, repair and transfer. Integration ownership concerns how contributions become a usable result. Neither one transfers the person's accountability for reliance. This distinction helps participants delegate work while keeping responsibility for integration explicit.

### What the next agent needs to know

Suppose the estimator's direction is “Try changes to the working estimate. Leave the issued fee alone.” A shorter version, “You may change the estimate,” has removed the most important part of the grant. A long account of the last estimate could lose the same condition among particulars that no longer apply.

The short `init-prompt.md` used in Chirality projects establishes which project and instructions the agent has reached. The project's `AGENTS.md` gives the standing authority, the choices kept by the owner, the selected Library and the route into the work. Two common passages describe how the work and the agents are organized. The project supplies its own limits. An owner who authorizes a team to prepare a release in one project has said nothing about who may release another product.

A person can approach the same work from either end. Starting with a purpose, which deliverable is responsible and what do its consumers need? Starting with an edit, which deliverables could it affect? The Library's [queries](../../tools/deliverables/README.md) answer from declared relationships and paths. The answer can miss an undeclared use. If a query fails, it gives no answer at all.

For a particular assignment, a contributor needs to know what to produce and why, which role and sources to use, what may be read or changed and which decisions are reserved. Who will integrate the result? How will it be examined, and how can the contributor reach the person or agent who made the assignment? The person directing the work can then ask for the comparison itself, follow it to its inputs and give a discrepancy back to the contributor who can repair it.

### Capability, authority and enforcement

A capable agent can perform an operation that it is not authorized to perform in the present undertaking. A host can permit a write that the project's instructions prohibit. And an authorized operation can remain technically unavailable. Capability, authority and host permission concern different relationships. Treating one as evidence of the others can cause practical errors.

Written instructions can set a procedural boundary without enforcing it. In the Root custody case in chapter 9, a separate process could still write to the held material. The useful finding was the actual limit of the arrangement. Coordination identified who should act, but it did not exclude other writers at the filesystem. A description of that arrangement as an enforced lock would have encouraged reliance on a protection that did not exist.

The distinction also affects how records represent action. A role name or a permission field cannot establish what an operation actually did. These distinctions let people examine a claim about control, and they do not require every practical safeguard to take the same technical form.

### Continuity through repair

An owner who knows the input basis, the attempted approaches and the governing conditions can often repair a finding better than a newly introduced agent. A separate reviewer can challenge assumptions while the implementation owner keeps continuity. If each small correction goes to a new agent, the result can be many completed tasks but little completed work.

The boundary of the assignment matters. A contributor that was asked only for a first fragment can reasonably stop there, even when the intended result needs connected repair and reconciliation. A broader boundary can remove interruptions without a reduction in scrutiny. Chapter 9 examines such a change in Root's practice.

Independence remains necessary where the claim needs it. A review adds little when another agent only confirms the author's summary. Its value depends on access to the actual candidate and the relevant sources. It also depends on the possibility of finding a premise that the author did not test.

The Library's [review rule](../../AGENTS.md#how-agents-are-organised) gives a disagreement a practical test. A reviewer can point to a failing check, reproduce the problem, or identify a written criterion or contract that the result misses. A suggestion about a clearer presentation may be worth taking even when it gives no reason to stop the work. A reproduced defect earns a check that would have caught it.

Ordinarily there is one round. When a blocking finding calls for repair, a fresh reviewer can make one further examination of what failed, including the new check. The limit brings remaining questions to the integrator. It cannot make an unmet condition disappear or transfer a decision the owner kept. In the Library itself, every pull request receives independent review. For a consequential change the reviewer performs the decisive comparison at the revision in question.

A proposed instruction raises a further question. Would an agent given that instruction recognize what to do in the circumstances that prompted it? For an instruction intended to change behavior, the Library calls for a fresh agent to try it on a representative assignment without the author's conclusions. A reviewer can find an ambiguity in a paragraph. A blind trial can show that the agent never reaches the paragraph.

### Concurrent work and shared conditions

Separate source files do not ensure independence. Contributors can share a model state, a fixture, a numerical convention, a machine budget or limited review capacity. More simultaneous production can increase unfinished work if integration becomes the bottleneck.

A common premise can make concurrent work possible, and it can also multiply a defect. A small connecting exercise can expose a mistaken interface before many components depend on it. After the relevant premise is established, its evidence can support further work. That evidence need not be repeated simply because another agent now carries the work.

A temporary resource limit belongs to its setting. If someone treats it as a permanent staffing doctrine, they confuse a condition of one undertaking with the general method. In the same way, the absence of a declared dependency cannot prove that two actions are independent.

### A return that reaches its recipient

Coordination depends on actual communication mechanisms. A prepared prompt, a dispatched task, a completed operation and a received result are different events. A contributor can finish in a separate session while the coordinator receives only silence. A summary of expected behavior can hide the fact that nothing ran.

These distinctions have a practical consequence. When a return is uncertain, examining the actual operation and available result helps the coordinator distinguish missing work from missing communication. A repeated request for status does not fix an assignment that was never dispatched or a broken return route. The necessary mechanism belongs in the host and project instructions that use it. The general lesson is that the relationship must actually exist.

Useful coordination includes the cost of preparation, waiting, review and repair. Neither the number of workers nor the frequency of messages measures progress toward a result that someone can use. Ownership earns its value through that result and through the continuity that makes it possible.

## 6. What evidence can carry

<a id="evidence"></a>

### Claims and their grounds

Evidence has a subject and a scope. A parser test, a visual inspection, a source comparison and a user trial answer different questions. A polished representation cannot establish semantic correctness. A correct calculation does not establish that its published rendering keeps the result.

Verification concerns conformity to an identified requirement, claim or reference. Validation concerns fitness for intended use. Tools also use these words for narrower operations, so the actual subject matters more than the label. Acceptance of a document's format alone does not show whether the document promises a useful product.

The Root F-02 case in chapter 9 shows why a claim needs grounds that suit its actual subject. A current caller and executable behavior challenged a plausible broad interpretation and required a narrower explanation with better support. A successful check alone would not have explained what was wrong with the earlier interpretation.

### Consequence, detectability and independence

A wrong result that looks plausible can be more dangerous than an obvious failure. So numerical errors, permission mistakes and silent data loss often need stronger examination than a reversible change of wording. The value of a check depends on the failure it can expose and on the consequence of missing that failure.

A shared oracle can make many results agree while it carries the same mistaken assumption into all of them. Independent examination concerns preparation and grounds, not only different identities in a review record. It can use a source comparison, another derivation, a difficult case or scrutiny of the oracle itself.

Proportionate examination is an argument about adequate grounds under the governing conditions. It does not permit anyone to abandon an adopted criterion because the criterion is inconvenient. If a criterion is wrong, that becomes a substantive question for the appropriate decision. It is not an excuse to redefine a failed result as a pass.

### An examination that can distinguish the answers

Consider the claim that a revised schedule keeps the issued comparison available. A test opens the comparison and finds the same finish date. The program could have calculated the date again from unchanged inputs. It might never have stored the earlier result.

Now change an input known to move the finish and calculate the new schedule. Open both the issued comparison and the working one. If the old date appears in both places, the test has uncovered a different mistake. A useful examination makes room for each wrong answer to show itself.

The [scope of work method](../../workflows/scope-of-work/WORKFLOW.md#verification-entries) distinguishes three grounds for a conclusion. An executable check can establish that the issued values stayed fixed while the working values changed. A comparison with a named, independently prepared schedule can test whether the dates are right. The lead engineer can judge whether the information shown is adequate to offer the date to the client. A computer can run both of the first two examinations. What distinguishes them is where the answer comes from.

The awkward question at setup is what faulty result could still pass the proposed examination. It is particularly revealing across contributions. A writer can save the right values and a reader can display them correctly in isolation, while the combined program opens the wrong revision. A short exercise through the real connection can be worth more than another examination of either part alone.

In an existing project, the proposed arrangement may describe parts that nobody has built. A check of today's product needs the files that exist today. People considering the change need to see the proposed parts as well. The [Engine structure](https://github.com/sgttomas/chirality-engine/blob/e26787a2d1354b7ac0974eea6e5f3943a8d40bcd/execution/PRODUCT_STRUCTURE.md) keeps the target agreements visible separately from the tables its build checks read. A part enters the live tables with the change that supplies it. An accepted design and a working part can then have different dates without either account misleading its reader.

### The development environment as part of the method

If the proposal must always identify the calculation it quotes, what happens when a second way of preparing proposals is added? A reminder to include the identity has to reach every author. A result that can only be created with its calculation identity carries that condition into the next use. There is still a question for the reviewer. Can the right number be attached to the wrong calculation?

This is why [preparing the software environment](../../workflows/project-setup/resources/software-activation.md) is itself work to plan. Types and the build system can prevent some mistakes. A test can exercise a representative path from input to use. A team can measure whether its tests run the changed calculation, then deliberately alter the calculation in a test copy. If the result changes and every test still passes, what were those tests checking? Each required check should be able to name the criterion, interface promise, boundary or earlier defect it protects.

The checks can themselves lose contact with the work. If a calculation moves to another part of the program and a check still runs only on the old part, a successful run can mean that it examined nothing relevant. A useful trial during the move leaves some work in each place and asks the check to find a known error in each. The [Engine's development instructions](https://github.com/sgttomas/chirality-engine/blob/e26787a2d1354b7ac0974eea6e5f3943a8d40bcd/AGENTS.md) give one instance of selecting checks from the change, exercising the product and retaining independent review on every route.

The Library also describes a conditional alternative for software projects. Before ordinary code changes within established boundaries can rely on automatic checks in place of individual review, the team must try known bad changes against the real controls and show that each is stopped or sent for review. Published interfaces must be covered, and the owner must accept the arrangement. Changes to the controls or expected values, published interfaces, commitments, high-consequence parts or governing instructions still call for independent scrutiny. So do the adequacy of a deliverable's checks before work relies on them and the combined result at completion. The [published evidence](https://github.com/sgttomas/chirality-library/releases/tag/library-v3.8.0) leaves the full arrangement untried.

An example of examining the controls themselves appears in [SWBPIPE's build-order work](https://github.com/sgttomas/SWBPIPE/pull/758). A trial introduced a dependency from the solver kernel to the model records that the agreed structure excluded. The local and hosted checks rejected that change. This is evidence about one boundary in the development environment. It says nothing about the accuracy of a stress result.

### Candidate identity and evidence reuse

An examination needs a candidate that people can identify. A moving branch name, a screenshot from an earlier build or a flattened extract of a source can refer to a different subject from the one under discussion. A hash can make that identity precise. It does not show that the check was adequate.

Earlier evidence can stay applicable when the conditions that support its claim stay unchanged. Those conditions can include requirements, inputs, implementation, the check and the environment. A changed document does not necessarily invalidate an executable path that was tested before. And an unchanged executable can still face a new use that its earlier tests did not address.

So the question is whether evidence applies. It is not a choice between universal reuse and universal repetition. A copied table can need checks of placement and rendering without a new derivation of unchanged numbers. A different consumer can need new interface evidence even when the copied bytes are identical.

The library delivery case separated two kinds of support that a summary can easily merge. The match between the complete archive and Git established which source was supplied. Selected operations on an extracted archive established bounded behavior. The first result could be exhaustive about file identity, while the second stayed selective about use. Neither result had to claim more than it established for the combination to be useful to a recipient.

Retained evidence serves examination or recovery. The form and duration of retention depend on that use and its governing obligations. A raw log can be essential for one claim, while a reproducible fixture and a source binding are enough for another. Missing evidence remains a limit. A narrative written afterward cannot silently become an observation made at the time.

### What a failure changes

A failure can come from the product, the environment, the test or its assumptions. A passing rerun can reveal variability without proof that the cause is repaired. If someone changes an expected value only to silence the failure, they change the question and keep the appearance of an answer.

A consequential finding can invalidate one dependency without invalidating everything around it. Keeping valid work depends on understanding what changed. A simple reduction in testing does not give that understanding. The same understanding lets independent work continue while participants investigate the affected claim.

A useful examination stays open to the possibility that its own framing is wrong. The question then becomes which response fits: repair the implementation, improve the evidence, or reconsider the commitment. Those responses have different consequences and different decision rights.

## 7. Change, continuity and delivery

<a id="continuity"></a>

### Where a decision takes effect

People can discuss a decision accurately while the decision fails to reach the source that governs work. A person approves a changed behavior, but the requirement still promises the old behavior. Or the implementation changes, but its consumer still relies on the earlier interface. The problem is the broken connection between the decision and its use.

The right source depends on what changed. A product commitment, a technical realization and a shared method have different homes. One decision can affect several owners, and each owner is responsible for the consequences in their contribution. A second register that repeats all their decisions cannot replace those changes.

Version history keeps earlier meaning, so each current document need not narrate it. Historical evidence describes its actual subject. An update to a present account does not make an old test describe new bytes. And a later understanding does not erase the significance of a failed attempt.

### Which text did the person accept?

A person reads an estimate and agrees to the work it covers, subject to an exclusion. While the proposal is being assembled an agent corrects a heading. Another removes the exclusion, believing that it describes an option already declined. The latest copy looks cleaner. A mark against the estimate saying “approved” gives the next reader no means of distinguishing those edits.

In the Library's current software requirements and decomposition methods, Git keeps the revisions and the pull request carries the owner's words, the examined revision and the extent of the decision. The handoff identifies the merged revision, the paths, the decision and the remaining conditions. It matters that the text entering use is the text examined. If the proposal lost the exclusion during integration, a successful merge would leave a different undertaking on offer. The [Engine's product definition](https://github.com/sgttomas/chirality-engine/pull/46) and [decomposition](https://github.com/sgttomas/chirality-engine/pull/47) show how a later participant can follow that relationship.

Before integration, [reconciliation](../../workflows/bounded-reconciliation/WORKFLOW.md) asks what the change actually did to the affected scopes, needs and checks. A moved calculation may need an updated reference. A missing exclusion may need a repair. An authorized decision to include the option may require an earlier criterion and the check that upholds it to change together. These conclusions call for different acts even when the proposed edit looks the same.

### Records and recovery

Records can support a decision, an examination, an operation or recovery. They can also be part of the product: an accepted model history or a required professional record can be an output that someone relies on. Their value depends on that use, not on a general preference for more documents or for fewer.

A growing history of routine activity can make the current question harder to find. The Library's instructions now leave out recovery notes altogether, together with receipts, run records and accounts of the work. A record needs a concrete consumer, an acceptance requirement or a recovery need, and recovery begins with the actual state of the work and the current authority over it. A note that only restates what people can recover more reliably from the source becomes a second account to maintain, and it can come to disagree with the source it describes.

Interrupted operations show why actual state matters. If a write or a release occurred but its confirmation was lost, a repeat can cause a second, unintended action. A successful preparation step is different from execution. An absent narrative is different from absent work. Recovery concerns the usable basis, the actual operation, the remaining conditions and the present authority.

Committed history and untracked local work need different care. A reproducible build directory can be disposable. A unique local fixture or an active operation may not be. Retirement can keep an identifiable earlier result while it removes that result from current work. Restoration of an old source does not by itself reactivate the undertaking that once used it.

### Discovery and reliance

A stable discovery pointer helps someone find a current edition. Reliance on exact content needs a more specific subject. A decision or comparison can depend on a named edition and revision after the discovery pointer has moved elsewhere.

These relationships are compatible. An index can show a successor without adopting it for every consumer. A project can follow development on a branch or keep a published source. The participants who rely on the chosen relationship need to understand it.

A historical citation can keep a meaning that a later explanation develops differently. If people treat every old reference as stale, they erase the difference between current discovery and an actual earlier reliance. But an old citation is not enough if a current instruction silently promises a different behavior.

### Positions in development

Development can be discussed in positions: conceptual, front-end engineering design, 30%, 60%, 90% and delivery. These positions describe what has become established enough for dependent work. They do not measure code, cost or elapsed effort. Their usefulness depends on the questions they expose in a particular undertaking.

Conceptual work concerns the intended result and plausible means. Front-end engineering design develops scope and the principal interfaces. Around the 30% position, the execution responsibilities and the conditions for useful production should be clear. Around 60%, consequential design and integration premises become important grounds for more dependent work. Around 90%, the intended contributions come together for concentrated examination of their combined use.

These descriptions are abstractions. A small undertaking can combine several questions in one conversation. A substantial project can have different contributions at different positions. A late interface finding can reopen one premise without a return of the whole project to its beginning. The descriptions become harmful when a label demands ceremonial outputs regardless of the actual work.

Where a person adopts a gate, its decision has an identified subject and authority. Where nobody adopted a gate, a chapter heading does not create one. The Root case in chapter 9 records actual gate decisions by the owner and keeps their limited meaning.

### Completion and the recipient

Completion concerns fulfillment of the agreed work and its required examination. Integration concerns whether contributions form a usable combined result. A source merge can contribute to integration without establishing it. The recipient's activity gives the distinction practical meaning: each component can pass its own checks while the assembled product fails to keep accepted state.

Before another closing activity can be justified, there is a question: what claim would it establish? Existing evidence may already support the agreed result. Or the connecting path or the actual form of delivery may still be unexamined. If all remaining uncertainty counts as missing work, completion becomes impossible. If missing required work counts as mere uncertainty, the work looks complete when it is not.

Delivery transfers an identified result, with the information and continuing responsibilities that its use needs. Acceptance is an authorized act concerning a subject, a scope and a purpose. Release authorizes making an identified result available for a stated audience or use. Reliance is someone's use of a contribution as a basis for action or decision. These events can occur together, but their subjects and consequences stay different.

A source archive, an installed application and an issued technical document make different demands on their recipients. Identity, instructions, limitations and recovery matter according to the selected form. A narrower result can be useful when its scope is explicitly authorized. It does not fulfill a broader obligation merely because it is ready to deliver.

## 8. After completion

<a id="after-completion"></a>

### An undertaking ends while its result continues

People can use, depend on and question a result long after the undertaking that produced it ends. A library edition, an installed application or an issued calculation can remain in use after the producing undertaking ends. If people confuse the undertaking with its result, maintenance becomes hard to describe.

One error treats each later improvement as evidence that the earlier work was never complete. The accepted result goes back to an earlier percentage position, and its whole basis becomes a candidate for repeated examination. The opposite error treats completion as the end of responsibility, so a recipient's consequential finding has no owner. Between these errors lies a quieter failure. Current sources move on while users stay uncertain about what changed since the edition they adopted.

An acceptance remains an actual historical decision about an identified subject, evidence and limitations. It is not a guarantee that the assessment was infallible. Later evidence can show that an earlier completion claim was wrong, that a commitment was not fulfilled, or that a result people relied on needs correction or withdrawal. The record of the decision can stay while the present assessment changes.

Anyone can raise such a finding and its evidence. The decision to revise acceptance, restrict authorized use or withdraw a release belongs to whoever holds the relevant acceptance or release authority. A new need is different. It does not become an unfulfilled old commitment merely because it is now important.

The phrase “after 100%” is useful only when this distinction stays intact. It identifies work after people have considered an undertaking complete. It does not mean that every possible use was qualified, or that the product has no further room for change. A completed result can stay adequate for its selected use while a later undertaking develops something further.

### Different findings, different consequences

A defect is a failure to meet a commitment that applies to the accepted subject. A repair can keep the commitment and change the implementation. The finding also raises a question about past or continuing reliance, because someone can depend on behavior that the edition does not provide. Those who hold the relevant authority consider that consequence when deciding whether notice, correction, restricted use or withdrawal is warranted. A merged repair does not by itself answer the recipient's question.

A recipient can also show that the result meets its stated commitments but is unfit for the use that those commitments were meant to serve. This is a validation gap. The examination may have established conformity accurately, while the chosen criteria missed something consequential about the purpose. The finding goes back to the people responsible for the commitments and the intended use. It can warrant a revised basis, a changed permitted use or further examination.

Passing checks alone cannot resolve such a gap. And not every later preference shows one. What matters is how the finding relates to the original intended activity, and what evidence shows that the result is inadequate.

An implementation refinement can improve the means without a change to the promised behavior. A factual clarification can improve the explanation without a change to what the product did. Both can be small, but neither is automatically harmless. A person can rely on an explanation to decide whether an operation is suitable. A changed implementation can affect a consumer whose assumptions were not recorded locally.

A changed environment or dependency gives another possibility. The source can stay identical while the operating system, the input range or a supporting component changes. Earlier evidence can remain an accurate account of its subject without establishing the new use. The maintenance question then concerns how the retained result relates to the changed circumstances. It is not necessarily a question of an original defect.

A new priority or a requested capability can change the intended result itself. Its authority comes from a current undertaking or an applicable standing grant, not from the earlier acceptance of a product. Some of this work is an ordinary bounded extension. Other work changes the product's commitments enough to need a revised basis. A full definition exercise for every repair is no more adequate than treating every extension as maintenance that is already authorized.

One report can contain several of these meanings. A misleading behavior can expose a product defect, a poor explanation and an examination method that missed a class of failure. A product repair addresses one consequence, and reflection on the shared practice addresses another. These distinctions help people understand the report. They are not an exhaustive classification that every finding must pass through.

### The reach of a later change

A change can be local in how it is made and wide in its effects. One validator condition can change which inputs the validator accepts from many consumers. A substantial explanatory revision can leave all their adopted instructions untouched. Examination follows the changed claim, the relationships it affects and the consequences of error. It does not follow the age of the product or the number of edited lines.

The account of evidence reuse in chapter 6 applies here too. A repaired interface can warrant focused regression and consumer checks without a repeat of an unrelated product qualification. When the subject of each check stays explicit, people can understand both the reuse of evidence and the need for new verification.

A published edition keeps its identity while maintained sources continue to develop. A correction can appear as an identified successor with a meaningful account of the change. It need not silently replace the bytes that earlier evidence and decisions named. A consumer can then assess the consequences and keep its own basis for current reliance.

This separation also means that a merged source repair is not necessarily delivered. The recipient can use an older package, a copied instruction or a product that embeds a selected library revision. Publication and adoption connect the changed result to those actual uses. Whether accumulated changes warrant another edition is a decision about their usefulness, their risk and their intended recipients. A calendar interval or a count of commits can prompt that decision but cannot make it.

Current descriptions matter between releases. A sentence can mislead a reader when it presents development material as part of a published edition. An old statement that an approval is still pending can also mislead. History can keep the sequence. But a person should not have to reconstruct that history only to identify what a current statement refers to.

### Continuing ownership without endless work

The participants in a later undertaking can differ from those who produced the original result. Continuity depends on the maintained project's responsibilities, recoverable source, evidence and limitations. It also depends on the actual arrangements with recipients. It does not need one agent session to stay alive indefinitely, or a comprehensive registry of every possible consumer.

Each later piece of work still needs a clear purpose, authority and a usable result. A request and a focused examination can be enough. An adopted support obligation can itself authorize and require responses. Its scope matters, just as the scope of a new assignment does. Without such an obligation, an old improvement idea does not become an active task.

A maintained product can also reach the end of its maintained life. Retirement concerns which work and support will continue, how existing reliance is treated and which source stays recoverable. Retirement need not erase earlier editions, and recovery need not reactivate development. Where known reliance or an adopted arrangement continues, its consequence deserves explicit treatment. An assumption that silence ended the relationship is not such treatment.

So maintenance lets completion stay meaningful without making the result immune to further understanding. The work can end. Responsibility and later inquiry take the forms that the actual product, commitments and people warrant.

## 9. A library learning from its own work

<a id="library-case"></a>

The following episodes concern the concentrated Root library undertaking from PRD acceptance on October 31 to the release record on November 1, 2026. That undertaking built on months of earlier development. This chapter is a documentary examination of identified source and review records. It does not execute the reported tests again, and its conclusions concern these cases. App and SWBPIPE appear through bounded consumer evidence, not as freshly qualified products. The links at the end of this chapter lead to public accounts of the work. The earlier pull request numbers and integration revisions identify records in the original, now private repository. Readers can examine the accounts, although the underlying exchanges and runs are not all public.

### A draft interpretation challenged in review

The F-02 undertaking addressed how shared references apply. Some passages mixed reusable concepts with historical product ownership, or appeared to impose Root governance on independent projects. An agent wrote a draft qualification that treated part of the format-validation account as legacy-only.

Before integration, an independent examination compared the draft with the actual code. It exposed a counterexample: a current ScopeOfWork caller and validator still depended on the distinction that the account described. The broad interpretation would have made the explanation easier to simplify, but only by misdescribing a live use. The repair qualified the actual scope. It did not erase current behavior or historical adopted contracts.

The episode supports the value of review with access to the actual code and its consumers. A plausible proposed explanation was corrected before it became integrated guidance. It was not a deployed interpretation whose failure appeared later through user experience. Consistency among the draft documents alone would not have exposed the error.


### A boundary that made work too small

During F-02, the owner also questioned the scale of what the undertaking returned. An early touchpoint for interpretation had become a stop before the connected publication work was carried through. The owner authorized a trial of a more coherent boundary. The implementation owner then carried the reference changes, the rendered publication and the reconciliation through as one result.

The first reflective conclusion was that the existing ownership guidance could stay while its application changed. Later discussion separated orchestration from reflection and led to a small separate `reflect-on-work` method. The two have different subjects. Orchestration carries connected contributions to a result. Reflection examines whether the chosen practice serves the intended purpose.

The record supports those interpretations and their actual consequences. It gives no controlled comparison of productivity. Fewer fragmented returns can be useful to the person without support for a general numerical claim about efficiency.

### Reconsidering where instructions belong

The owner questioned how agents were using the bundled change workflow. The [maintenance account](https://github.com/sgttomas/chirality-library/blob/1d536c58b787db14d544783667e0fbe4d8c44cbd/execution/PKG-02/DEL-02-01/Work/MaintenanceBasis.md#retirement-and-retained-means) gives the practical reason for retiring it. Agents could carry ordinary Git work from an authorized assignment and the conventions of the repository.

The library undertaking removed the change workflow and the Root change skill. It moved the needed Git conventions and a recovery entry into the standing repository instructions. Detailed recovery guidance stayed available on demand. The removal of two packages redistributed guidance. It did not by itself establish a reduction in attention, interruption or maintenance cost.

The retirement did not silently substitute an unrelated method. Explicit selections of the removed packages and of the historical CHANGE route failed, while historical identities and source pins stayed recoverable. Bounded inspections of consumers separated known present uses from uses that were not searched or that were selected dynamically.

The episode connects a poor fit with agent use to a changed assessment of what agents can carry without a separate procedure. Their consequences depend on the functions that stayed and on the actual consumers. Deleted text is not by itself evidence of reduced burden.

### Reflection and the 60% decision

The owner asked for an actual use of the newly adopted reflective method to examine readiness at 60%. Its first recorded application here was by the Agent 0 that had developed it. The inquiry considered what was established, what the next work would rely on, and whether more activity was necessary. It found stale standing descriptions, together with bounded evidence that supported a decision to proceed.

The consequence was factual reconciliation and further concrete work, including fresh-reader discovery and a broader source-delivery candidate. The owner made the gate decision. The later 90% assessment assembled evidence for specific claims across the seven deliverables. It kept the limits of the named-reader, custody and archive cases.

The reflection did not need to find a new mechanism to be useful. It helped separate work that would improve the result from activity that would only repeat an examination. The outcome also showed why current descriptions matter. A correct historical account can mislead when a sentence in the present tense still says that a decision is pending.

### An identified delivery

Library 1.0.0 was accepted and published from `fc73de583d25bf792d5c3abb3bf1ac8e0c38f7d6`. The delivery preparation checked that the complete source archive matched the Git bytes and executable modes. It also checked that resources and notices were retained. It reused selected behavioral evidence where operational sources were unchanged. After publication, the public archive and checksum were downloaded and compared with the prepared result.

The named App-reader case had established capture, declaration and content identity for particular package bytes, through a reader at an identified App revision. It did not supply evidence of runtime execution or universal adoption. The custody case was labeled, and the holder and the maintainer were the same. A write from a separate process exposed the absence of filesystem exclusion. These limits were part of the accepted result.

So a useful library edition could be completed without proof of every imaginable later use. Its usefulness depended on how four things related: actual commitments, bounded evidence, an identifiable delivered subject and the owner's decision. The publication remained available for each consumer to inspect and adopt independently.

### After the edition

The [consumer account](https://github.com/sgttomas/chirality-library/blob/1d536c58b787db14d544783667e0fbe4d8c44cbd/execution/PKG-05/DEL-05-01/Work/ConsumerBasis.md#consumer-subscription-and-update-guidance) describes a small improvement after release. A returning reader needed to find out what had changed before deciding whether to take another edition. The README explained how to follow releases and compare the material in use. The team walked through that route. It configured no subscription for a user and tested no delivery of a notification.

The [account of the decision](https://github.com/sgttomas/chirality-library/blob/1d536c58b787db14d544783667e0fbe4d8c44cbd/execution/PKG-04/DEL-04-02/Work/ReflectiveBasis.md) describes a newly stated need. The earlier commitment could have been fulfilled and the reader could still have needed better guidance. The change reached the maintained README while the published archive kept its identity. How readers used the advice and whether they adopted another edition remained open.

### Sources for the case

- [F-02 applicability and repair](https://github.com/sgttomas/chirality-library/blob/1d536c58b787db14d544783667e0fbe4d8c44cbd/execution/PKG-02/DEL-02-02/Work/Applicability.md), integrated in PR #1783 at `1357d706ea77497903976bf159f3880bea4d1360`.
- [Reflective basis](https://github.com/sgttomas/chirality-library/blob/1d536c58b787db14d544783667e0fbe4d8c44cbd/execution/PKG-04/DEL-04-02/Work/ReflectiveBasis.md) and [maintenance basis](https://github.com/sgttomas/chirality-library/blob/1d536c58b787db14d544783667e0fbe4d8c44cbd/execution/PKG-02/DEL-02-01/Work/MaintenanceBasis.md), including PR #1785, integrated at `047da79894bc5631dca564a30113f2cd26ec7ae1`.
- The [publication notes](https://github.com/sgttomas/chirality-library/blob/1d536c58b787db14d544783667e0fbe4d8c44cbd/execution/PKG-05/DEL-05-01/Work/PublicationNotes.md) identify the work on discovery and the owner's decisions. PR #1786, integrated at `547e7d7f833f9bec351f7a034bddd7c1a37db15a`, records the 60% standing and the bounded fresh-reader examination. PR #1788 carries the later factual reconciliation of needs. PR #1789 records the owner's 90% decision.
- [Consumer basis](https://github.com/sgttomas/chirality-library/blob/1d536c58b787db14d544783667e0fbe4d8c44cbd/execution/PKG-05/DEL-05-01/Work/ConsumerBasis.md) keeps selected evidence about obtaining, readers, the archive and change inspection. Library 1.0.0 identifies the released source and artifact. The earlier repository identifies the release record as PR #1791 at `ceb2d9bd72bd8bdd6c8b959836d6fe83a60d802c` and the guidance change as PR #1792 at `843824e10e0664a2cb5251280e863fd7b4f3e4f8`.

## 10. A constructed document-review undertaking

<a id="document-case"></a>

This is a constructed example. It shows relationships among purpose, state, evidence and responsibility. It is not a report of App behavior or a new requirement for that product.

### From an implementation request to a useful result

A person asks for an agent review panel in a document editor. Discussion shows that the required activity is to inspect proposals while the person keeps control of accepted text. A rejection must leave the document unchanged. An accepted change must be recoverable through undo and persistence.

The implementation owner finds an existing proposal representation, a document store and a history mechanism. The display can show several proposals, but the apply operation assumes one current proposal. This finding changes the next useful work: the connecting behavior needs examination before the interface becomes broader.

The bounded undertaking includes display, acceptance, rejection, undo and the behavior on save and reopen. It excludes automatic acceptance and unrelated redesign of the editor. The need on the document store is stated as rejection of a stale base revision. The need on the history mechanism is the ability to reverse the accepted change without a change to unrelated edits.

The difference between a component and the condition it must meet makes parallel work possible. An interface illustration can proceed independently of the store implementation, while persistence and permission behavior receive separate examination. The boundary of the assignment concerns a usable path, not only a set of edited files.

### A private success that fails in combination

The implementation generates a proposal against a known revision. The person accepts it, and the result is saved and reopened. Display checks and storage checks pass separately. The connected exercise shows that reopening loses the proposal identity that undo needs.

The finding is not a reason to discard the whole design, and it is not evidence that the passing unit checks were worthless. It identifies a relationship that those checks did not establish. The implementation owner repairs the history representation and repeats the affected path, including rejected and stale proposals. Unchanged display evidence stays applicable to its actual subject.

Next, the participants consider a simpler repair that looks convenient: remove undo for changes that agents generate. That repair would change the commitment instead of fulfilling it. The proposal needs a substantive decision about consequence. A revised expected result that makes the existing test pass is not such a decision.

### What the person receives

The final result includes a path that can be demonstrated: proposal, acceptance or rejection, persistence and recovery, with the relevant limitations. The product description matches what the implementation actually does. The person can see the difference between a permitted design refinement and a changed promise.

A merge identifies a source result. Whether it is enough for acceptance or release depends on the selected subject and the remaining conditions. If the same path later meets a different persistence backend, the earlier case gives relevant questions and partial evidence. It does not give an automatic qualification.

The force of the example lies in the connection among the activity, the commitment and the examination. Its sequence is one constructed way for those relationships to become visible. A repeat of its steps in another product would not guarantee that the important failure was found.

### A constructed continuation after acceptance

Suppose the document editor has been accepted for the stated use. A later recipient finds that a rejection after an interrupted save leaves a proposal applied. The report concerns an apparent failure of the accepted commitment, not a request for a new feature. Reproduction and diagnosis would establish the affected conditions. The consequence for people who already rely on that behavior would stay a separate question from whether a patch passes its checks.

A request for batch acceptance has a different subject. It changes the activity that the person wants to perform, and it can need new commitments about which proposals are considered together. An upgrade of the storage library raises a third question. The intended behavior can stay the same while the conditions that supported earlier persistence evidence change.

These situations can warrant work of different scope, even though each arrives after completion. The earlier edition and its evidence stay identifiable. The current assessment can change where a defect undermines it, while valid evidence stays useful elsewhere. The constructed continuation shows why a maintenance label alone cannot decide the necessary authority, examination or delivery.

## 11. Two constructed contrasts

<a id="contrasts"></a>

These examples are also constructed. Their difference in scale helps to examine proportionality without equating it with vagueness or weak assurance.

### A small correction

A person asks for a correction to a confusing error message. The agent reads the current message, its caller and the relevant test. The message describes a format error as a permission failure. The distinction matters because the message sends the user toward the wrong remedy.

The bounded change repairs the wording and exercises the affected path. It leaves permission behavior unchanged. Under suitable project rules, one agent can carry this work through without a manager hierarchy, a new project definition or a global census of relationships.

Small work still has a substantive question: does the corrected message accurately explain the condition and a useful next action? The nature of the claim and its consequences justify a shorter process. The number of changed lines alone does not. If the investigation had instead exposed an authorization defect, the appropriate work and examination would change with that finding.

### A parallel technical investigation

A project compares approaches to a consequential calculation. The contributors share an input definition, an acceptance basis and an independent reference. The coordinator examines whether that reference supports the intended range, and whether the contributions use compatible units and conventions.

Several approaches can then proceed at the same time. One contributor reports a discrepancy outside the range that the reference supports. That observation limits the comparison. It does not by itself establish an implementation error or invalidate the other results. Another contributor finds a units inconsistency in the shared input definition. That finding can affect all dependent results, even when each implementation is sound.

The two findings need different responses. The first needs an adequate basis for the disputed comparison. The second needs a correction of the common input and a reasoned assessment of which results it affects. More workers cannot make up for a mistaken shared premise. And an adequate shared premise does not justify holding independent work behind an unrelated delay.

The final comparison states its actual coverage, limitations and material differences. The responsible person chooses on the basis of the intended use and its consequences. The person does not select a winner by test count or execution speed. These are explanatory possibilities, and the case gives no benchmark result for SWBPIPE or any other named solver.

## 12. Reflection across undertakings

<a id="reflection"></a>

### Experience that changes the question

Reflection can examine whether a local result fulfills its commitment. It can also reach the framing of that commitment, or the chosen practice itself. A troublesome result can show missing behavior, inadequate evidence, a mistaken interpretation or an unsuitable approach. These possibilities are related but not interchangeable.

In the Root case, review against an actual caller changed a draft explanation. The owner's experience of fragmented returns changed the size of a useful undertaking. The first concerned how a shared claim applies. The second concerned how work was carried. They did not need the same mechanism, although both affected the library's practice.

A repeated difficulty can suggest a shared cause. Recurrence alone cannot establish that cause. Similar symptoms can come from different conditions, and one consequential event can be enough to expose a serious defect. The value of reflection depends on how experience, explanation and consequence relate.

### Learning across projects

The thesis brings App and SWBPIPE into its argument through identified documentary and implementation bases. Its evidence account of October 30 includes App redevelopment and stored SWBPIPE comparison material, with the limits that the [thesis source account](../thesis/README.md#source-basis-and-historical-editions) states. That work makes project experience available for a wider inquiry. It does not turn this book into a report of fresh tests.

The differences between the projects give material for this inquiry. A workflow-authoring environment raises questions about proposal, review and use. An engineering analysis product raises questions about assumptions, numerical meaning and reliance. The library's own development raises questions about instructions, explanation and the maintenance of the means used to maintain them. These are areas of inquiry. The book does not claim that they are resolved, or that the named products exhaust them.

The author has described the early connections as occasional interventions. A more recent example can be followed from the [Engine's decomposition](https://github.com/sgttomas/chirality-engine/pull/47) and [setup](https://github.com/sgttomas/chirality-engine/pull/49) to [four changes in the Library](https://github.com/sgttomas/chirality-library/pull/71). The Engine and Library compared their experience, Root checked the account against the record, and the owner considered what to change.

Two readers had examined the same proposed decomposition. One compared the registers and ran the validators. The other also followed the proposal into the existing code and found seven problems that called for repair. The number matters less than the difference in what the readers could see. Looking again at the same registers would still have left the existing code out of the comparison.

The revised methods ask for inexpensive trials of consequential assumptions about outside tools before settling the structure, and for comparison with the existing implementation in the final audit. At setup they ask which wrong result could pass the proposed check and what existing checks could miss when code moves. The [new validators](https://github.com/sgttomas/chirality-library/pull/72) can find a missing entry in a table. A contribution can have an entry and still be impossible to examine in the order proposed.

[SWBPIPE selected the later Library edition](https://github.com/sgttomas/SWBPIPE/pull/731). Its own work on the undefined support in chapter 4 shows why writing the scopes can send a question back to the division of work. The sequence makes the change and the later choice of method visible. It cannot show what that team would have discovered using its previous method.

Project owners and their Agent 0s can bring consequential experience into shared reflection. That experience can warrant a changed explanation, method or tool. It can also give a reason to keep the existing practice. Further selection and use can then challenge the result. A development instruction and a method embedded in a product are different consumers. When the library makes a revision available, that does not show that either consumer has adopted it.

This movement has no necessary cadence, and no report is due for every event. Not every local repair must become a change to the shared library. A particular constraint of one project can stay local. The reflective question is what should travel, what should stay situated, and what evidence supports that distinction.

### When the agents examine their own work

Suppose an agent reports that the comparison in the proposal went stale because the estimator omitted the new rate. Before adding a reminder to every brief, the team has a narrower question. Which rate did the calculation actually use?

In this constructed case the saved calculation contains the new rate. The page the engineer received still carries the earlier fee. A permitted record of the exchange shows that the agent was asked to update the calculation. The record ends before the proposal was prepared. It supports a statement about the request. It cannot establish who prepared the page, or whether the page was meant to preserve an earlier offer. The apparent omission has turned into a question about the identity and purpose of the figures being compared.

An agent can use the record of its own work to recover a question or test an explanation. Ordinarily the returned work and the sources it names are the first things to examine. In the Library's assignment practice, the assigner consults the assignee's session when the return is missing or disagrees with the work. Even with permission to read it, a conversation may omit a decision made elsewhere. A project need not collect everyone's conversations to ask a good question.

If the page was meant to carry the new fee, correcting it and getting it to its intended recipients addresses the immediate discrepancy. The next inquiry concerns the method. Would binding each quoted fee to its calculation prevent a silent substitution? A fresh agent could try the revised method on a second proposal without being told what went wrong in the first. One trial should require the earlier offer to remain intact. Another should require the working proposal to change. A method that always selects the latest result would fail the first.

The inquiry can turn on its own means. If the original question had been “Which instruction did the estimator miss?”, a diligent search could have supplied a list and left the wrong fee unexplained. The ability to reconsider that question is part of what the person and agent can learn together. Whether a change helps in later work remains open until someone examines that use.

### The book among the means of working

The book is one possible expression of this reflection. It develops connections and tensions that would overwhelm concise instructions. A workflow can offer a practical course of action. The book can examine why that course is useful, where it becomes a burden, and what its abstractions leave out.

A publication's lack of operational authority does not make its reasons irrelevant. Those reasons, and experience, can challenge instructions. A contradiction can become a finding for the people responsible for the practice. While they examine that question, the current commitments keep their actual standing. The inquiry itself does not give permission to abandon them.

The relation also runs toward the publication. A method that works under conditions the book did not expect can expose a weak generalization. A clear instruction can show that an elaborate explanation has lost contact with its purpose. Reflection can revise the account. It does not require practice to conform to every sentence of the account.

The book's contents can make its subjects easy to find without predicting every occasion for reading. A person can read the book on its own, or people and agents can explore it through their actual inquiry. Reading can change what a participant notices. It does not establish shared understanding merely because the same text has entered several contexts.

### Burden and the cost of a useful result

A fast draft can be expensive after people count preparation, review, correction and recovery. More concurrent work can increase waiting. Fewer interruptions can be valuable, but silence can also hide an unexamined choice. Counts of files, agents, tests or messages are observations. Their significance depends on what was produced and what it cost to make the result usable.

The length of an instruction is a poor measure of its burden. One sentence can require hundreds of artifacts. A substantial explanation can prevent repeated misunderstanding without assigning any recurring work. A retired control can return under a new name when people no longer understand its original purpose.

The thesis's [reading of Polanyi](../thesis/03_philosophical_framework.md#365-what-the-chirality-metaphor-contributes) gives this concern a positive account. Attention can proceed from subsidiary particulars toward a meaningful whole. Records and instructions help when they support attention to the work. They cause trouble when their maintenance becomes the focal activity and displaces what they were meant to make understandable. This is the thesis's interpretive grounding, not a new empirical finding about every record system.

The thesis's [development history](../thesis/appendix_e_development_history.md#e32-the-warrant-sequence) describes an earlier sequence that treated citation, review and authentication as stages of improving warrant. Later reconsideration separated unlike relationships instead of adding another stage. The [experience notes](https://github.com/sgttomas/chirality-library/blob/5ae5a126872ed72af8a63d20b6369b98788e3ff8/workflows/coordinated-knowledge-work/REVIEW-NOTES.md) of the coordinated-knowledge-work workflow, since retired and cited here at its last source, similarly connected guidance to reported incidents and kept their evidential limits. These accounts make changes to an abstraction open to examination. They do not prove that every later simplification improves practice.

The effects of an instruction change also depend on its actual consumers and on the tools that enforce it. If a validator still rejects a newly authorized operation, the revised prose has not made that route usable. If CI still requires a retired artifact, the retired duty still consumes work. The F-02 counterexample exposed the complementary mistake in a draft: the draft treated behavior as legacy while a current caller still used it. Reflection on practice must reach these relationships if its conclusions are to take effect.

Mechanical repetition sometimes warrants a tool. That tool brings its own costs of selection, failure and maintenance. Automation can answer the wrong question reliably. Its value depends on how the operation relates to the decision it supports. The fact that an agent no longer performs the operation by hand does not establish that value.

The [revision of the common instructions](https://github.com/sgttomas/chirality-library/pull/73) tested a simple editorial judgment. How much of the text could be left to the checks? A reviewer tried placing extra material where only a scope and its declaration belonged. The existing checks accepted it. Deleting the written rule on the assumption that a check already held it would have lost the rule. A later [trial of the shorter text](https://github.com/sgttomas/chirality-library/releases/tag/library-v3.8.0) found that an agent read its role and reconciled the result, yet opened the scopes only at reconciliation. A useful result, a missed instruction and an unproved benefit can all be present in the same trial.

### Questions that remain open

How much common orientation helps an agent recognize a consequential distinction, without making every task carry a growing set of instructions? How can a project keep the reason for a practice while it lets later experience change that practice? When does a useful local solution deserve a shared form? And when does generalization erase the circumstances that made the solution useful?

These questions are not missing steps in a universal process. They stay open because situations, capabilities and commitments can change. The available evidence supports particular conclusions and leaves room for people to discover an important relationship elsewhere.

The thesis identifies [self-confirmation](../thesis/09_discussion.md#95-summary) as a danger for its own practice. The danger applies here too, because the agents that draft and examine this book share much of its conceptual basis. And the first use of the reflective method in the Root case was close to the design of that method. Agreement among these agents can improve an argument. It does not independently demonstrate the framework's efficacy. Documented local achievements still count for what they establish.

The continuing worth of this account depends on whether it helps people and agents make these relationships understandable and discuss their consequences. The same work from which it draws its substance can correct it. A coherent book is an achievement in explanation. The practice remains larger than the explanation.

## 13. Distinctions used in this book

<a id="vocabulary"></a>

These terms express distinctions that the argument uses. The [thesis glossary](../thesis/glossary.md) develops their conceptual background. In a particular undertaking, their use still depends on identifying the actual subject and conditions.

| Term | Meaning in this account |
| --- | --- |
| Accountability | Answerability for commitments and consequences. Execution responsibility can be delegated without transferring the person's responsibility for reliance. |
| Reckoning | The investigation, interpretation, inference, planning, criticism, checking and adaptive action that this framework attributes to the agent. |
| Judgment | The person's situated, committed engagement with what the work means, what matters and what they will stand behind. |
| Knowledge | A knower's situated achievement of understanding. It can be incomplete, mistaken or revised. |
| Information | Material that can be recorded, transmitted and compared. It can support knowing without being identical with it. |
| Commitment | In a production contract, an adopted obligation. In the account of judgment, the person's engagement with what they will stand behind. The subject and context show which of these related senses applies. |
| Assumption | A provisional basis for reasoning. Its grounds and consequences remain open to examination. |
| Proposal | A candidate choice. Permission to develop it does not imply its acceptance. |
| Observation | An account of what occurred under identified conditions. |
| Claim | An assertion about a subject. Its grounds, if any, and its limits can be examined. |
| Evidence | Observation or reasoning that supports an identified claim under stated conditions. |
| Capability | What a participant or tool can do under the stated conditions. |
| Authorization | Authority to undertake an action within the assignment and the governing commitments. |
| Host permission | A technical allowance or restriction that a controlled execution path enforces. |
| Agent 0 | Responsibility for purpose, alignment and continuity with the person, including keeping reserved choices visible. |
| Type 1 agent | An agent that carries one undertaking in its own thread alongside Agent 0, with responsibility for how its contributions fit together. |
| Type 2 agent | A child with one bounded assignment. It reports to the agent that delegated it and starts no other agent. |
| Role | A description of a contribution and its responsibility. Its name alone grants neither authority nor host permission. |
| Contribution owner | The participant responsible for assigned work through examination, repair and transfer. |
| Integration owner | The participant responsible for how contributions become a usable combined result. |
| Deliverable | An intended contribution with conditions and assigned responsibility. It is distinct from the files or identifiers that represent it. |
| Module | A part of the product that hides a decision that can change independently or carries calls across a boundary. One package answers for its published promises. |
| Interface | What a part makes available to others, the conditions it must continue to meet and where that agreement is defined. |
| Allocation | Where each contribution changes the product. A contribution can rely on a part without altering it. |
| Integrated path | A connected use of the product through which the team can examine the combined result. |
| Production contract | The connection among a contribution, its outputs, the governing criteria, the interfaces and the basis for examination. |
| Dependency condition | What a consumer needs from a supplier, and at what point. |
| Integration | Bringing related contributions into a usable result and examining their relationships and remaining conditions. |
| Source integration | Bringing a change into a selected source revision, for example by a Git merge. |
| Completion | Fulfillment of agreed work and its required examination within the authorized scope. |
| Edition | An identified state of a work, made available for selection, with its own content and standing. |
| Maintained source | The source that can continue to develop after an edition is identified. Later changes do not silently alter that edition. |
| Delivery | Transfer of an identified result with the information and continuing responsibilities that its use needs. |
| Acceptance | An authorized act concerning an identified subject, scope and purpose. |
| Release | Authorization to make an identified result available for a stated audience or use. |
| Reliance | Use of a contribution as a basis for a decision or action, with responsibility for that use. |
| Verification | Examination of conformity to specified requirements, or to an identified claim or reference. |
| Validation | Examination of fitness for intended use. Narrower uses of the term in tools need their actual subject identified. |
| Reflection | Examination, with the person, of the meaning, framing and usefulness of the work or the practice. It can support retention as well as change. |
| Reconciliation | Comparison of actual results and evidence with the affected commitments and descriptions, and transfer of warranted corrections into the sources that own them. |

## Sources

The philosophical distinctions draw on [The Chirality Framework](../thesis/CHIRALITY_FRAMEWORK.md), particularly its account of knowing, judgment and the accountability gap. The maintained [thesis](../thesis/README.md) contains the fuller argument, the references and the dated evidence. This book does not extend the empirical claims of the thesis by restating them. The descriptions of current software practice use the Library methods at [edition 3.8.0](https://github.com/sgttomas/chirality-library/tree/library-v3.8.0/workflows). Product examples identify their own sources. The source revision and content identity of this edition accompany its rendered form. The publication index distinguishes discovery of an edition from adoption of its content.
