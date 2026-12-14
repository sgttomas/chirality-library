---
name: software-decomp
description: Organize software intent into cohesive work domains and implementable bounded contexts.
metadata:
  kind: instruction
  surface: workflow
---

# software-decomp

Use this workflow to divide accepted software intent into bounded work
and to examine the product structure beside it. A team can trace a proposed
change to the Modules where it lands and a required behaviour to the
decisions and Interfaces that make it possible.

## Method

WORKING_ITEMS coordinates the work and integrates bounded contributions
from TASK. Follow the [shared method](resources/method.md) with the
[software contract](resources/contract.md). Establish the accepted basis,
propose the division with its examinations, then have the final candidate
independently audited before the human decides on downstream use.

For a larger project that includes software, start with `project-decomp`
for the whole. Apply the software examinations here to the executable
parts within that division.

## Resources

Keep the complete package together. If a resource is missing, identify
the affected step and recover the file from the selected origin and
revision. Load [product structure](resources/product-structure.md)
when preparing group 2, auditing the proposal or handing it to setup.
Resolve tool commands against the declared tool root. An in-flight project
keeps its adopted edition. See [recovery](resources/method.md#recovery).
