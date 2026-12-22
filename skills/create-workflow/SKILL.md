---
name: create-workflow
description: Design, write or revise a T3 Code Workflow. Use when someone wants guided steps, handoffs, waits or a way to revisit work across sessions. Selecting this skill starts no run.
metadata:
  kind: instruction
  surface: skill
---
# Create a workflow

Start with what the person wants to accomplish and what they would
otherwise have to remember, repeat or coordinate. Find the point where
someone needs to know what is ready, what is missing and what can happen
next. Use their current way of working as the comparison.

[Eligible roles](execution.json) are HELP_HUMAN, HELPS_HUMANS,
WORKING_ITEMS and TASK. TASK contributes a bounded part without delegating.
The assignment determines which design, writing and examination are
authorized. The operator controls deployment and execution.

## Choose what the program should carry

A plan can guide one conversation. A formula or a script can repeat a
calculation. A [skill](../create-skill/SKILL.md) can help the next agent
make a judgment about how to proceed. A workflow earns its cost when the
route itself needs to survive a pause, guide a newcomer, or coordinate
contributions without depending on one agent remembering the whole job.
If the simpler means serve, return those and stop.

Work back from one result a recipient can use. Let existing instruments
do the work they already handle well. Use code for determinate operations,
an agent for a bounded inquiry and a person for decisions they retain.
Keep alternatives open where the method is still developing. A user
may already have a valid result and can enter there.

## Make a handoff that can be revisited

For each consequential transition, identify the input and its revision,
what the step produces, how someone can check it, and who can decide
whether it is fit for the next use. Reuse the project's records. Show the
user the next useful action and any choice still theirs. A step can finish
by returning a gap. Only advance work whose conditions are satisfied.
For example, a check can establish that a requirements document exists.
If the next step needs the owner's acceptance, establish which revision
they accepted. Let the person return to it without repeating earlier work.

For an agent step, prepare the actual brief. Identify the project, role,
permitted effects, selected skill and revision, needed resources and
expected return. For example, a software decomposition brief selects
`Skill: software-decomp` for the `WORKING_ITEMS` role. Check [selection and limits](../../tools/skill_runtime/README.md)
for that role. Supply the authorized material or a verified way to reach
it from the step. A name alone can select a different copy. Distinguish
what was requested, supplied and enforced. A structured answer can pass
its schema while examining the wrong work. Keep a required independent
examination separate from authorship and implementation.

When returning after a wait, distinguish a stored observation from a new
reading. Preserve the basis of earlier decisions. Recheck current authority
before acting. When a source changes, trace the affected uses and reopen
only what depends on the change. Follow the project's change route for a
revised commitment. If needed, begin a new run from the revised basis
rather than replaying a completed step and treating it as fresh.

## Write against the intended T3 Code version

Use the upstream [t3-workflows skill](https://github.com/pingdotgg/t3code/blob/7d83e0cad934e53da313b1e4e410695d9706669d/skills/t3-workflows/SKILL.md)
for TypeScript, steps, agent calls, waits, triggers, versioning and
recovery. This link is the Library's 0.1.17 reference. Check the actual
server build and its matching authoring guidance. If the skill is absent
from provider discovery, consult the identified source directly where
permitted. If the contract cannot be established, return the design and
name what remains unverified. Never invent a host operation.

Keep the inputs and branch conditions visible in the definition. Give
each named operation a stable name unique in the run. Put fresh reads
and external effects in steps whose replay and retry behaviour you have
checked. Pass only what the next participant needs. Check what the
server retains before putting private material in inputs, prompts,
answers or results.

### When work runs on another machine

Identify where each operation takes effect. In the 0.1.17
[linked environment example](https://github.com/pingdotgg/t3code/blob/7d83e0cad934e53da313b1e4e410695d9706669d/skills/t3-workflows/SKILL.md#L188),
the workflow stays on its server and the agent thread runs on the
selected machine. If it disconnects, preserve the intended destination.
Do not silently reroute the work to another host.

Use an existing environment when it serves. If a run needs a temporary
machine, identify the external means to provision, link and remove it.
Use the run's identity to find the same machine after an interrupted request.
Before disposal, verify the results the recipient needs are usable
elsewhere and account for work still using the machine. Preserve the
only copy if transfer is uncertain.

In this version [`onEnd`](https://github.com/pingdotgg/t3code/blob/7d83e0cad934e53da313b1e4e410695d9706669d/skills/t3-workflows/SKILL.md#L101-L128)
runs on completion, stop, skip or cancellation. A pause leaves the run
open. Design cleanup to handle a missing or partly created resource,
repeat safely and leave the operator a way to recover if cleanup fails.

### Before host evaluation

For an authorized implementation, produce an inspectable definition
and its necessary dependencies. Keep drafts **outside watched folders
and loaders**. Even saving for validation can run code. Before any host
evaluation establish the permitted server, inputs, storage, recipients,
triggers and effects with its owner. A request to author a definition
does not authorize loading, enabling or running it. See the Library's
[execution conditions](../../docs/PRD.md#lib-16--choose-executable-coordination).

## Challenge the route

Trace the draft without evaluating it. What if a person declines, a
source changes during a wait or an agent never returns? Preserve the
difference between refusal and technical failure. Never retry a refusal
as a failed operation. If an external effect may have occurred, establish
its outcome or verified protection against duplication before retrying.
Account for automatic retries and resumes. If an outcome is unknown,
stop further effects until someone can resolve it. Keep compatible definitions and
dependencies for unfinished runs.

Where separately authorized, [exercise the system](../exercise-the-system/SKILL.md)
on an isolated host with harmless substitutes. Include a normal finish
and the interruption that could mislead a recipient. Compare with the
ordinary route. Return the design or draft, what was actually exercised,
what remains open and where the user can resume. Keep the underlying
skills usable independently.
