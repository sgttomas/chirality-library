---
name: software-decomp
description: Divide accepted software intent into cohesive work domains and implementable bounded contexts. Map modules, interfaces and shared changes, then check order, depth and an integrated path before setup.
metadata:
  kind: instruction
  surface: skill
---

# Divide software work and examine the product structure

Use this skill to divide accepted software intent into bounded work
and to examine the product structure beside it. A team can trace a proposed
change to the Modules where it lands and a required behaviour to the
decisions and Interfaces that make it possible.

## Method

Only [WORKING_ITEMS](execution.json) selects this skill. It coordinates
the work and integrates bounded contributions from TASK under their briefs.
Follow the [shared method](resources/method.md) with the
[software contract](resources/contract.md). Establish the accepted basis,
propose the division with its examinations, then have the final candidate
independently audited before the human decides on downstream use.

For a larger project that includes software, start with
[project-decomp](../project-decomp/SKILL.md) for the whole.
Apply the software examinations here to the executable
parts within that division.

## Resources

Keep the complete package together. If a resource is missing, identify
the affected step and obtain the file from the selected origin and
revision. Load [product structure](resources/product-structure.md)
when preparing group 2, auditing the proposal or handing it to setup.
Find the [register and structure checks](../../tools/validation/README.md)
under the selected Library root. Check prerequisites and coverage against
the [working package](resources/contract.md#working-package). Report skipped
checks and inspect the affected mappings directly. For work already
underway, establish the [adopted basis](resources/method.md#recovery).
