---
name: tools-skill-runtime-guide
description: Resolve a role and selected skills, inspect assignment limits and compare packages across sources.
metadata:
  kind: instruction
  surface: tool
---
# Resolve a skill

Run from an extracted Library with Python 3.12 or later and PyYAML 6 or
later. These tools need neither Git nor network access. To select a role,
one skill and a resource for the current stage, run

```sh
python3 -B tools/skill_runtime/resolve_skill.py --root . --role TASK \
  --skill dependency-extract --resource resources/brief.md
```

Exit 0 returns JSON. The `context` entries contain the role instruction,
`skills/dependency-extract/SKILL.md` and the requested brief, each with
its path and SHA-256 digest. Omit the skill and resources for a role alone.
Repeat `--resource` for additional package-relative text files when exactly
one skill is selected. Missing files, links and paths outside that package
fail. Try `--resource resources/missing.md` to see exit 2 and a diagnostic
on stderr. Check the exact package and filename before retrying.

The resolver reads one root, writes no project files, launches no agent and
runs no selected command. Keep its output private. It can contain instructions,
assignment text and absolute paths. Input digests identify what the resolver
read. Verify delivery and enforcement separately with the host.

## Select an origin

`--skill` or a brief's `Skill` accepts a bare name or
`sourceRootId:source:skill:name`. A qualified selection must match
`skills/catalog.yaml`. Use repeated `--method` arguments for ordered
object references or qualified identities. For example, run

```sh
python3 -B tools/skill_runtime/resolve_skill.py --root . --role TASK \
  --method '{"kind":"skill","name":"bounded-reconciliation"}' \
  --method chirality-library:bundled:skill:dependency-extract
```

The brief equivalent is a `methods` array with the same objects or strings.
For a qualified object include both `sourceRootId` and `source`. The resolver
preserves the order and repetitions in the list, then appends a distinct
`Skill` if supplied. Use just one source for the list. Conflicting selections,
retired fields, unknown names, other kinds and foreign origins fail.
`method_selection` records the original and normalized inputs. `methods`
identifies each chosen origin.

Each package needs an explicit `execution.json`. Only the roles named in
`compatible_roles` are eligible. An empty list admits none. The resolver
checks the whole package even without `skills/index.json`. For bundled skills
it verifies the package against the running Library's `skills/integrity.json`.
`method_executions` gives the restrictions, file hashes and package digest.
`configuration_basis` identifies the registry, catalog, integrity file,
companions and supplied input files used for this selection.

A caller combining roots must expose all qualified matches and its choice in
project, user, bundled order. A malformed higher-priority match blocks
unqualified selection. A single-root result cannot establish a host's choice.
Keep private drafts outside discovery until the person chooses the destination.

For a local example, set `PROJECT` to a separate root with the v5
[role registry and instructions](../../agents/registry.json), needed tools,
a package at `skills/local-method/SKILL.md`, its companion and `notes.md`.
Use strict JSON for `skills/catalog.yaml`. A project catalog can contain
`{"schema":"chirality-skill-catalog/v1","library":{"source":"project","sourceRootId":"lab"}}`.
Build the local index, validate the collection, check freshness and select the project copy.

```sh
python3 -B tools/validation/build_skill_index.py --root "$PROJECT"
python3 -B tools/validation/validate_skill_metadata.py --root "$PROJECT" --json
python3 -B tools/validation/build_skill_index.py --root "$PROJECT" --check
python3 -B tools/skill_runtime/resolve_skill.py --root "$PROJECT" --role TASK \
  --skill lab:project:skill:local-method --resource notes.md
```

Only the build writes `skills/index.json`. Invalid inputs or a missing or
stale index fail validation or checking with exit 1. Correct the source
and rebuild. Inspect the project identity and selected notes in the result.

## Bind an assignment

Supply an inline JSON object with `--brief` and the active checkout with
`--repo-root`. For example, save the following as `brief.json` in a scratch
directory. Set `BRIEF` to its path. The example selects the current directory
as the scope and requests no edits.

```json
{"Skill":"scope-of-work","ScopePath":".","ApplyEdits":false}
```

```sh
python3 -B tools/skill_runtime/resolve_skill.py --root . --role TASK \
  --brief "$BRIEF" --repo-root .
```

The resolver derives `scope_path` from the normalized scope. Without that
binding the skill's command expressions fail. A missing tool also fails.
Check the named file under the instruction root's `tools/` directory.

`InitTaskPath` or `INIT_TASK_PATH` selects a structured file. Otherwise the
resolver looks for `INIT-TASK.md` under `ScopePath`, then `DeliverablePath`.
A YAML mapping or frontmatter fills omitted fields. Translate any prose into
explicit authorized fields before use. The result keeps `brief_inputs`
and the normalized `brief`. Contradictory paths, selections, commands and
policy bindings fail. A file's explicit denial of edits remains binding.

Path tokens `{REPO_ROOT}`, `{INSTRUCTION_ROOT}` and `{WORKING_ROOT}`
identify the active checkout, instruction source and working root respectively.
Relative paths start at the checkout. Set `WorkingRoot` or `WORKING_ROOT`
inside it, or let the scope identify a `projects/<name>` or `domains/<name>`
root. Other scopes use the checkout. `DeliverablePath` supplies the scope only
when `ScopePath` is absent. The scope must exist inside the working root.
`TaskProfile` may be empty, `NONE` or `DELIVERABLE_TASK`. It grants no rights.

Writes require `ApplyEdits: true`, explicit `AllowedWriteTargets` within the
working root and the `write` capability in every applicable policy. Otherwise
the CLI emits empty `allowed_write_targets` and removes `write`. The host
must check actual effects, including matches of target patterns and links.

## Inspect policy

`--policy` takes a JSON object with optional `host`, `brief` and `bindings`
objects. Role, skill, host and brief capability lists intersect. Host and
brief layers may specify `capabilities` and `commands` independently.
`AllowedTools` in a structured brief supplies command expressions.
A command uses `<interpreter> tools/path:<scope_glob>`. Python options
such as `-B` are not part of the expression. Bind placeholders
such as `{scope_path}` to concrete strings in `bindings` or through the
assignment. The result includes bound expressions and absolute tool paths.

To try a denial, put `{"host":{"commands":[]}}` in a scratch JSON file.
Add `--policy` and its path to the scope example above. Resolution succeeds
and `resolved_commands` marks each command `denied`. In
`effective_tools.commands.all_of`, each layer must permit every target.
Alternatives within one layer are choices. An empty layer denies all
commands. An omitted command restriction adds no constraint. A status of
`check-targets` requires checking the actual targets with `command_allowed`.
The host must also determine the required capabilities and enforce them.
Direct reading without PyYAML leaves normalization and policy unverified.

## Compare skills

Follow [Compare Library derivations](../../skills/compare-library-derivations/SKILL.md)
to identify the local variation and the proposed source. Each root needs
its own catalog, role files, selected packages and referenced tools.
Set `LOCAL` to the local root. For the running Library as the proposal, run

```sh
python3 -B -m tools.skill_runtime.compare_skills --local "$LOCAL" \
  --proposed . --skill dependency-extract
```

Repeat `--skill` for other names. For renamed copies, use
`--map LOCAL_NAME PROPOSED_NAME [PRIOR_NAME]`. A missing prior name uses
the proposed name. Conflicting choices for a local name are ambiguous.
Supply `--policy FILE` for the same restrictions and bindings across all
roots. Comparison covers package files, role instructions, direct command
tools and effective restrictions for eligible roles.

Add `--prior ROOT` to compare all three pairs. Without it the comparison
cannot attribute a difference to local or upstream change. For a bundled
source at another v5 revision, use `--prior-integrity SHA256` or
`--proposed-integrity SHA256` with the independently verified 64-digit
hexadecimal SHA-256 digest of that revision's `skills/integrity.json`.
Never take the expected digest from the copy under examination.
Omission uses the running Library's reference.

Inspect JSON `status`, coverage, origins, pairwise differences and source
errors. Exit 0 means `equal` and 1 means `different`. Exit 2 covers `empty`
(no selection), `failed`, `partial` and invalid invocations. A missing prior
can leave a usable partial pair. Check the requested names, files, bindings
and integrity references before retrying. The report contains names, paths
and digests. Keep it private. Comparison runs no selected command, changes
no adoption record and establishes neither ancestry nor host enforcement.
