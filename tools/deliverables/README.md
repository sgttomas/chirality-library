---
name: tools-deliverables-guide
description: Deliverable queries.
metadata:
  kind: instruction
  surface: tool
---
# Deliverable queries

Run from the selected Git repository with Python 3 and PyYAML. The repository
must have a resolvable `HEAD`; `--project` names an existing directory within it
and requires an explicit `--project` path:

```sh
python3 -B -m tools.deliverables --project projects/example check
python3 -B -m tools.deliverables --project projects/example neighborhood DEL-01-01
python3 -B -m tools.deliverables --project projects/example impact DEL-01-01
python3 -B -m tools.deliverables --project projects/example touches HEAD
python3 -B -m tools.deliverables --project projects/example dag-diff baseline-tag
```

Output is JSON; queries write nothing. `-B` keeps Python from leaving cache
files beside the tools, where they would make a release folder differ from
its archive. The basis names HEAD and observed
working-tree changes. Every relationship cites its source file and need index.
Metadata can live in flat deliverable folders or package phase folders; no move
or migration is performed. Without the CLI, PyYAML, Git or HEAD, inspect the
relevant declarations and source evidence directly and state the query limit.

## Locate work in the Library

State the question, source revision and search bounds. From a purpose,
find the responsible contribution in the [division of work](../../execution/_Decomposition/PROJECT_DECOMP.md#8-deliverables-and-formation-obligations)
and its numeric identity, scope items, objectives and expected outputs
in the [register](../../execution/_Decomposition/Deliverables.csv).
Read its scope, inputs and consumers before examining the code.
Each `execution/PKG-nn/DEL-nn-nn/` holds only `ScopeOfWork.md` and
`deliverable.yaml`. Code, tests, schemas, fixtures and validation
references stay in the project's code locations outside `execution/`.

For instance, a search of the scopes for the Library entry leads to
[DEL-01-01](../../execution/PKG-01/DEL-01-01/ScopeOfWork.md). From
this checkout's root with the prerequisites above, the following query
shows declared inputs and the deliverables that consume it.

```sh
python3 -B -m tools.deliverables --project . neighborhood DEL-01-01
```

From an implementation change, use
`python3 -B -m tools.deliverables --project . touches main...HEAD` with
both revisions available. Follow references to what governs each
affected use. Compare declarations with actual callers. Distinguish
stated needs, inferred relationships and unresolved sources. Report
unexamined areas and failed queries, inspect the files directly and
continue unaffected work. An unavailable query establishes no empty set.

## Consumer-local declarations

`deliverable.yaml` requires `id` and a `needs` list. The `id` uses the numeric
DEL prefix for dependency binding; an accepted suffix-bearing PROJECT identity
and its metadata remain unchanged. A named DEL folder and that YAML binding
must agree. The query reader accepts optional `name`, `code_paths` and
`checks`. Paths and globs are project-relative. [Current preparation](../../skills/project-setup/resources/current-project.md#structural-preparation)
also requires the accepted name. A successful query alone cannot verify
that name. For example:

```yaml
id: DEL-01-01
needs:
  - from: DEL-02-01
    condition: Interface dimensions checked for the selected operating case.
    when: Before issuing the affected drawing.
  - from: unknown
    condition: Identify the source of the equipment rating before its use.
  - from: external:recipient
    direction: downstream
    gating: false
    condition: Provide the agreed interface drawing for recipient review.
```

Every need has `from` and nonempty `condition`. Optional fields are `when`
and `gating` (boolean). Suppliers are local `DEL-nn-nn` IDs, `external:name`,
`doc:path`, `package:id`, or `unknown`. Preserve case, use, maturity and technical
holds in the condition and trigger. Distinct needs between the same endpoints
remain distinct declarations. `needs: []` means none declared yet; it is no
claim that the deliverable has no needs or that the set is complete.

A deliverable locality is `ScopeOfWork.md` and `deliverable.yaml`; keep
`code_paths` accurate. A need is a condition on what a neighbour observably
provides, stated in the provider's product terms;
[dependency-extract](../../skills/dependency-extract/SKILL.md#state-each-actual-need)
gives the test for one need.

The consumer states native upstream needs; reverse links are generated. A
producer-local `direction: downstream` is available for an actual obligation to
a nonlocal recipient, not a second native consumer list. It is listed as an
output, not a required input. A need never creates an obligation on the
provider by itself. Authoring and refresh use `dependency-extract`;
existing declarations are changed for their meaning, never retired merely
because a source scan did not rediscover them.

## Observation limits

`neighborhood` shows direct inputs, outward obligations and native consumers.
`impact` follows native consumers transitively, including non-gating links.
`check` rejects malformed YAML, duplicate keys/IDs, identity disagreement,
invalid targets and escaping paths. Missing suppliers, planned paths and cycles
are observations with exit 0; malformed input returns exit 2 and any usable
partial result. Reported cycles contain present native DEL nodes only, include
non-gating relationships, and exclude external/outward/unknown targets. They
are not a complete project graph or execution-blocker verdict.

`gating` is retained as a declared distinction for an undertaking's judgment;
these queries neither filter by it nor evaluate its condition. A present path
or supplier declaration establishes presence only. Suitability remains unknown.
Queries never mark completion, treat a merge as acceptance, run referenced
checks, lift technical holds, or infer readiness from lifecycle. Assess the
actual condition for its intended use with evidence and appropriate checks.

`touches` matches Git diff paths against code paths and deliverable localities;
several deliverables may match. `relevant` lists these matches.
`relevant_by_check` lists, for each deliverable, the changed files it names under
`checks` and does not already match. Such a file can still be unmapped.
Neither field finds a change that breaks a check without editing its file.
Run the checks that the relevant deliverables declare.

A single revision selects that commit's change
against its first parent (the empty tree for a root commit), regardless of
working-tree edits; explicit ranges are used as supplied. `PR:number` or a
GitHub PR URL requires authenticated `gh` and resolves base/head commits, then
diffs `base...head` locally. Both commits must be present; a missing commit is
an error, not a partial file list. This explicit network-capable selection is
not needed for local queries. Unmapped paths remain visible. On PRs,
`governance-harness` reports relevance and unmapped paths without failing its job.

`dag-diff` compares declarations at a supplied Git revision with working files,
preserving condition fields and multiplicity. Use the comparison to examine
changed declarations; establish an accepted baseline, acyclicity or condition
satisfaction from their applicable sources and checks. Keep dependency authority
in consumer-local declarations.
No CSV/Markdown dependency register, central currency record, migration adapter
or lifecycle state is read or written by this method.
