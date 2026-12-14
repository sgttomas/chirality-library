---
name: tools-scaffolding-guide
description: Prepare numeric localities, inspect earlier layouts and use snapshot helpers.
metadata:
  kind: instruction
  surface: tool
---
# Scaffolding tools

## Prepare a current locality

Run from the Library root with zsh, Python 3 and PyYAML. Set `PYTHON` to
select an interpreter. Start with an existing execution root and substitute
the accepted IDs and names from the decomposition.

```sh
zsh tools/scaffolding/scaffold_package.sh --current execution PKG-01 'Design'
zsh tools/scaffolding/scaffold_deliverable.sh --current execution/PKG-01 DEL-01-02 'Design basis'
zsh tools/validation/check_min_viable_fileset.sh --current --prepared execution/PKG-01/DEL-01-02 DEL-01-02
```

The package helper adds only the package directory. The deliverable helper
adds the deliverable directory and an initial `deliverable.yaml` with the
numeric ID, name and `needs: []`. This means no needs declared yet. Each
numeric part has two or three digits. Preserve leading zeros. A deliverable
ID may end in `_description` in the accepted source and command. Only its
numeric prefix binds the folder, declaration and scope.

A successful helper exits 0 and prints `CREATED_PATH` for each addition.
A repeat run preserves existing work, including empty files and authored
needs. It leaves an existing name in place. Compare names with the accepted
source yourself. A conflicting ID, malformed declaration, link or wrong
file type causes refusal without writes. Both helpers refuse legacy and
DOMAIN creation, including unflagged calls and the old memory option.
Creation fails with exit 2. Inspect the reported paths before resuming
after an interruption or an I/O failure.

## Inspect a locality

The prepared check above requires the numeric folders, a valid declaration
with matching ID and nonempty name, and matching scope identity if present.
After [authoring the scope](../../workflows/project-setup/resources/current-project.md),
omit `--prepared` to require the scope as well. Both checks read the scope
reader's front matter. Keep inline comments off the schema and ID values.
Run the [contract validator](../../workflows/scope-of-work/resources/tools.md)
separately to examine the production format and contents.

For an existing historical folder, use the unflagged fileset check. It
requires the four control files for DEL and KTY. For DEL it also checks
the declaration, any supplied accepted ID and the identity in any scope.
The four-document check takes only a folder and requires a complete
historical kit with no scope alongside it. Resolve a mixed kit with the
contract validator before considering any separately authorized conversion.

```sh
zsh tools/validation/check_min_viable_fileset.sh "$historical_folder"
zsh tools/validation/check_four_documents.sh "$historical_folder"
```

These checks print a structural result and write nothing. Exit 0 indicates
the selected check passed, 1 a finding or operational failure and 2 a usage
error. If a prerequisite is missing, inspect the files directly, state which
check was unavailable and restore the prerequisite before retrying. Earlier
creation and lifecycle procedures are preserved in
[Library 3.11.0](https://github.com/sgttomas/chirality-library/tree/library-v3.11.0/tools/scaffolding).

## Snapshots and pointers

Where a method uses these zsh helpers, supply its tool root, prefix and
label. Use the printed folder path. Creation adds a timestamped folder,
using suffixes from `_02` to `_99` on collision, and exits 1 if no name
is available. It never reuses a folder.

```sh
zsh tools/scaffolding/create_snapshot_folder.sh "$tool_root" "$prefix" "$label"
```

Only after verifying the snapshot and authority to select it, supply the
printed folder's basename. This replaces `_LATEST.md` in the tool root.
Check its contents before relying on the pointer.

```sh
zsh tools/scaffolding/update_latest_pointer.sh "$tool_root" "$snapshot_name"
```
