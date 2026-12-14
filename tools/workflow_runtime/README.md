---
name: tools-workflow-runtime-guide
description: Library workflow runtime utilities.
metadata:
  kind: instruction
  surface: tool
---
# Library workflow runtime utilities

Run from the extracted Library root with Python 3.12 or later. The resolver
reads one declared root. It selects a role from [the registry](../../agents/registry.json)
and loads only the requested methods and resources. This command needs no Git
checkout or network access.

```sh
python3 tools/workflow_runtime/resolve_workflow.py --root . --role TASK \
  --workflow dependency-extract --resource resources/brief.md
```

Exit 0 returns JSON with the role, method and brief resource in `context`,
SHA-256 hashes, configuration inputs and effective restrictions. A selection
error exits 2 with a diagnostic on stderr. For example, substitute
`--resource resources/missing.md` and check the selected package for the
correct path. If a required file is absent, restore it from that edition
before relying on the method. The resolver writes no project files, runs no
selected command and launches no agent.

## Select an origin

`--workflow` (or a brief's `Workflow`) names a workflow under that root.
A qualified reference such as `chirality-root:bundled:workflow:dependency-extract`
must agree with the root's `workflows/catalog.yaml`. Use repeatable
`--method` for ordered JSON references or qualified identities. A `Workflow`
equal to a listed method resolves once. Results distinguish inputs, mapping
decisions, normalized methods and fully qualified selections.

The [discovery rules](../../workflows/README.md#source-selection)
apply to a caller combining project, user and bundled roots. It must expose all
qualified matches and the selection in that order. A malformed higher-priority
match blocks unqualified fallback. The resolver cannot compare roots.
The [combining fixture](../validation/test_workflow_catalog.py) exercises that
exchange separately. Check the actual host before relying on its behaviour.

The bundled edition has no skills. To try a local skill, use a separate
root with its own v1 catalog, core workflows, role registry, instructions
and referenced tools. For a catalog declaring source `project` and
`sourceRootId` of `lab`, put the package at
`.agents/skills/local-method/SKILL.md` with matching `name`, a description
in YAML frontmatter, and a sibling `notes.md` resource. From that root,
with the Library tools and PyYAML available, run the following commands.
Skill validation reads the packages. The build writes `workflows/index.json`
in the local root. With `--check` it compares the index without writing.
A stale or missing index fails the check with
exit 1. Repair the sources and regenerate.

```sh
python3 tools/validation/validate_skill_metadata.py .agents/skills --json
python3 tools/validation/build_workflow_index.py --root .
python3 tools/validation/build_workflow_index.py --root . --check
python3 tools/workflow_runtime/resolve_workflow.py --root . --role TASK \
  --method lab:project:skill:local-method --resource notes.md
```

Check that `methods` identifies the project and `context` ends with its notes.
Use `python3 tools/validation/validate_skill_metadata.py skills --legacy-task-contract --json` on
an earlier TASK skill directory. The read-only check requires its profile,
version and three companion files. It rejects mixed execution policies.
With no directory argument the compatibility command checks workflows.

A retired identity fails as unknown. The three lens packages under
`preserved/workflows/` are outside discovery and direct selection. Read
earlier packages at their recorded edition. `TaskSkill` is retired.

A package's `compatible_roles` applies to the whole method. TASK receives a
bounded child workflow or a brief. A package without an execution companion
is compatible with HELP_HUMAN, HELPS_HUMANS, WORKING_ITEMS and TASK.
An empty list denies every role. INTERLOCUTOR resolves without a method for its ordinary
advisory brief and selects a method only when `compatible_roles` names it.
Authoring requires a roles list in every execution companion. For legacy
resolution only, an omitted list inherits the registered roles except
INTERLOCUTOR, including previously registered custom roles. A null, string,
duplicate entry or unknown role fails. Select resources explicitly through
repeatable `--resource` when exactly one method is selected. Omitted resources
are not read. Missing resources, escaping symlinks, unsupported qualified
origins, unknown packages, and incompatible roles fail resolution.

## Policy composition and tools

`--policy` accepts an object with optional `host`, `brief`, and `bindings`
objects. Host and brief tool objects may independently declare `capabilities`
and `commands`. Execution companions provide the workflow restriction.
Capability lists intersect. Omitted restrictions inherit and an empty list denies.
Command policy appears in `effective_tools.commands.all_of`. Every layer
must permit an operation, with alternatives inside each layer. This preserves
scope intersections without pretending one glob can represent every overlap.

Command expressions retain `<interpreter> tools/path:<scope_glob>`. Bindings
supply explicit placeholder values, such as `scope_path`. Missing bindings
fail. `resolved_commands` provides absolute tool paths rooted at `--root`,
independently from the working directory. `command_allowed` evaluates declared
interpreter, tool and target claims against each layer. The host must determine
and enforce actual command effects. Capabilities and command expressions are
different policy domains.

To try a denial, supply a JSON policy file containing
`{"host":{"commands":[]}}` with `--policy` in the first example. Resolution
still succeeds. The empty layer in `effective_tools.commands.all_of` denies
every command, even when the role has the `bash` capability.

## Structured brief compatibility

`--brief` requires PyYAML in the Python interpreter running the resolver,
including for JSON-only briefs. A missing dependency exits 2. Select an
interpreter with PyYAML or read the selected role, method and required
resources directly. Direct inspection leaves normalization and effective
policy unverified.

`--brief brief.json --repo-root /active/checkout` normalizes structured inline
fields and an optional structured `INIT-TASK.md`. The latter may be a YAML
mapping or YAML frontmatter. Free prose needs interpretation into these fields
by the caller; the utility does not infer authorization from prose.

`InitTaskPath`/`INIT_TASK_PATH` explicitly selects the file; otherwise the
normalizer checks `ScopePath/INIT-TASK.md` and then the legacy
`DeliverablePath/INIT-TASK.md`. File values fill omitted inline fields. Inline
values take precedence. Disagreeing paths, aliases or explicit policy bindings fail.
`DeliverablePath` supplies the context anchor only when `ScopePath` is absent.
`TaskProfile: DELIVERABLE_TASK` remains a compatibility label with no additional
method or permissions; unsupported profiles fail.

`REPO_ROOT`, `INSTRUCTION_ROOT` and `WORKING_ROOT` tokens resolve independently.
The runtime supplies the active checkout and instruction root. An explicit
working root must remain in that checkout; otherwise the nearest project or
domain containing the concrete context anchor supplies it, with the checkout
root as the root-governance fallback. CWD does not choose the working root.
Scope must exist within that root. Write targets are explicit, contained paths
or patterns; symlink escapes fail. `ApplyEdits: false` (also the structured
adapter default) yields no writable targets. A scope or profile never grants
writes. For prose briefs, the caller first makes authorized targets explicit.

`AllowedTools`, when supplied to the structured adapter, uses full command
expressions and narrows the brief policy. Native capability restrictions are
provided separately in `--policy`. Hosts must also enforce explicit write
targets. HELP_HUMAN can write when the normalized assignment authorizes targets
and effective host/tool policy permits `write`. The CLI emits
`allowed_write_targets`; without a write-authorized brief this is empty and
`write` is removed from the effective capabilities. An explicitly read-only
host or assignment remains read-only. Resolution does not itself grant or
enforce host permissions.

## Returns and source basis

Freeze the supplied role, workflow/resources, normalized brief and configuration
hashes at launch. Resolver input hashes mechanically record what this tool read;
they do not prove the host delivered that context to a model. Record the host's
actual context evidence separately. Adopt revised instructions between runs.

Keep successful completion, partial completion, blocked input, failed execution,
and the subject's acceptance verdict distinct. Return output paths and evidence,
resolved selections and policies, checks performed, unresolved questions, and
rerun requirements. Run records require an authorized destination like other
writes. A read-only executor returns its evidence to the caller's authorized
recorder. Companion resources are loaded when selected, with their paths and
hashes recorded; none is mandatory merely because older skill packages required
three companion files.
