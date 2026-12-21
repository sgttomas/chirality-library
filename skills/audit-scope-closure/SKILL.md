---
name: audit-scope-closure
description: Independently examine an accepted scope amendment, read-only, through implementation, reruns and affected uses beyond the diff. Report what still prevents closure.
metadata:
  kind: instruction
  surface: skill
---

# Examine closure of an accepted amendment

Use the [closure examination](resources/current-project.md) to follow an
accepted PROJECT or SOFTWARE amendment through implementation and into use.
Only a [TASK](execution.json) that neither authored nor applied the amendment
can take this assignment. If you took part in either, return the assignment
for independent examination. Do not delegate or write, even if the host
exposes those capabilities.

Read the project's decisions and applied revisions. Use the complete
Library revision for the decision groups in `scope-change`, the
`dependency-extract` query guide and the `project-setup` checks linked
from the examination. Verifying this package alone does not check those
other sources. If a source or comparison is unavailable, identify which
action it leaves unverified. Use only read-only checks within the brief.
The host must enforce any restrictions on shell commands.

Start with all accepted actions and propagation decisions.
Trace consequences into consumers, checks and derivatives even where the diff
shows no change. Return evidence for what was authorized, what was applied and
what reached its intended use. Name each outstanding action or missing check.
Withhold full closure while any required consequence remains unverified.
The project decides closure. This inquiry needs no executable workflow.
