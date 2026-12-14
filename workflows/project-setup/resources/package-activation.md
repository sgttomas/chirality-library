---
name: project-setup-package-activation
description: Plan and integrate package work from scope, actual input conditions and write ownership.
metadata:
  kind: instruction
  surface: reference
---
# Package activation and production

WORKING_ITEMS applies this method to a package-based undertaking; its general role also accepts other bounded undertakings.

1. Resolve PackageID, package path, selected deliverables, accepted source/decomposition basis, objective, completion criteria, authorization, dependencies, and write ownership. A single-deliverable undertaking selects that deliverable within its parent package.
2. Inspect the selected scope, needs, code, sources and available Git state.
   Use [read-only orientation](software-activation.md#read-only-orientation)
   for unfamiliar software. [Resolve the format](../../scope-of-work/resources/tools.md#inspect-the-format)
   as `SOW_V1`, `LEGACY_FOUR_DOC`, `MIGRATION_DUAL`, `AMBIGUOUS` or `INVALID`.
   Require exact isolated conversion authority for dual inputs. Hold dependent
   production on ambiguous or invalid inputs. Preserve historical evidence
   without requiring lifecycle files for current work.
3. Use [construct-local-work-graph](../../construct-local-work-graph/WORKFLOW.md)
   to plan from the scope and the consumer's needs. Establish which inputs
   actually support each use. Keep unknown sources, reciprocal needs and
   technical holds visible. Continue independent work. Revise the plan as
   evidence changes. A saved view supplies no authority.
   - Carry forward objective checks and their carriers, the thin end-to-end
     path and any coupled core that touch the selection.
   - Follow the stated order and treatments for shared files and contended
     Modules, including removals, additions without an extension point and
     changes from outside the steward Package. For a single Module, read these
     in Product Structure. Even changes in different Modules or through an
     extension point can proceed together only if the treatments, actual
     inputs and write ownership allow it.
   - Include objectives, read context, write ownership, integration owner,
     expected returns and concurrency. Size concurrent work to the shared
     budget for usage, memory, disk, builds and review. Contributors using
     one exhausted budget stop together. Limit finished work awaiting review
     to what reviewers can absorb.
4. Assign disjoint work whose actual input conditions permit the selected activity to TASK or an authorized ephemeral Type 2 instance. Each brief names its context, tools, writes, outputs, acceptance and the check that will be applied to the return, dependencies, and return path. Serialize overlapping writes. When two lanes change the same generated or registered artifact, whoever integrates second takes in the other's result and re-derives the artifact on top with its maintained tools. Never hand-merge generated files or pinned values. When a check is written for a criterion in a class the project's standing instructions single out for independent scrutiny, someone who did not write the check asks whether it could pass while the criterion is unmet.
5. Record, relay, amend, hold, replan, escalate, or route updates through the parent. Version amendments and preserve claim status and evidence. A direct-human manager presents cross-package decisions to the human.
6. Before integration, reconcile the concrete result and verification with affected ScopeOfWork and dependency conditions/pointers in the same change. The implementation owner carries this into every brief; TASKs report their slice's effects, and the integration owner checks the combined result. Revise what changed and preserve unchanged declarations. Use `bounded-reconciliation`; a no-edit finding needs only a brief return/PR statement. Missing required behavior remains unfinished work.
7. Verify the changed result, relevant consuming paths and permitted write scope.
Return usable outputs, checks and remaining conditions or reserved choices in the
actual review/change record. Follow
the owning project's Git conventions; integration is not owner acceptance or
release. Formal scope changes and explicitly adopted lifecycle decisions retain
their real authority. This method does not require routine receipts or a handoff
chain, and it does not itself require Git.

For separately authorized conversion, load the [representation migration method](../../scope-of-work/resources/representation-migration.md). Each child brief names affected OUT-*, REQ-*, AC-*, VER-* IDs or the frozen mapping basis and exact migration authority.
