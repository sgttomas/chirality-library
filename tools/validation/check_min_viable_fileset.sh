#!/bin/zsh
# Current preparation uses --current --prepared; after ScopeOfWork authoring,
# omit --prepared. Unflagged calls retain the legacy control-files contract.
if [[ "${1:-}" == "--current" ]]; then
  shift
  if ! command -v -- "${PYTHON:-python3}" >/dev/null; then
    print -u2 "FAIL: Python 3 unavailable. Set PYTHON to an interpreter with PyYAML."
    exit 1
  fi
  exec "${PYTHON:-python3}" -B "${0:A:h:h}/scaffolding/current_locality.py" check "$@"
fi
# check_min_viable_fileset.sh
# Verifies metadata and the native DEL identity/needs declaration.
#
# Usage: ./check_min_viable_fileset.sh <DELIVERABLE_PATH> [ACCEPTED_DEL_ID]
#
# Inputs:
#   DELIVERABLE_PATH — Path to a single deliverable folder
#
# Outputs:
#   PASS (exit 0) if required files and native DEL declaration are valid.
#   FAIL (exit 1) if required files are absent or DEL schema/identity disagrees.
#
# Example:
#   ./check_min_viable_fileset.sh ./execution/PKG-001_.../1_Working/DEL-001-01_...

if (( $# < 1 || $# > 2 )) || [[ -z $1 ]]; then
  print -u2 "Usage: $0 <DELIVERABLE_PATH> [ACCEPTED_DEL_ID]"
  exit 2
fi
DEL_PATH="${1:a}"
if [[ -L "$DEL_PATH" || ! -d "$DEL_PATH" ]]; then
  print "FAIL: expected a real historical locality directory: $DEL_PATH"
  exit 1
fi

REQUIRED_FILES=(
  "_STATUS.md"
  "_CONTEXT.md"
  "_REFERENCES.md"
  "_SEMANTIC.md"
)
if [[ "${DEL_PATH:t}" == DEL-* ]]; then
  REQUIRED_FILES+=("deliverable.yaml")
elif [[ ! "${DEL_PATH:t}" =~ '^KTY-[0-9]+(-[0-9]+)?([_-].+)?$' ]]; then
  print "FAIL: expected a historical DEL or KTY folder: $DEL_PATH"
  exit 1
elif (( $# == 2 )); then
  print "FAIL: an accepted DEL identity cannot be checked against a KTY folder"
  exit 1
fi

missing=()
for f in "${REQUIRED_FILES[@]}"; do
  if [[ ! -f "$DEL_PATH/$f" || ( "$f" != deliverable.yaml && -L "$DEL_PATH/$f" ) ]]; then
    missing+=("$f")
  fi
done

del_name=$(basename "$DEL_PATH")
del_id="${del_name%%_*}"

if [ ${#missing[@]} -eq 0 ]; then
  if [[ "${DEL_PATH:t}" == DEL-* ]]; then
    TOOL_ROOT="${0:A:h:h:h}"
    "${PYTHON:-python3}" -B - "$TOOL_ROOT" "$DEL_PATH" "${2:-}" <<'PY'
import re
import sys
from pathlib import Path

sys.path.insert(0, sys.argv[1])
from tools.deliverables.cli import Invalid, LOCALITY_ID, parse
from tools.scope_of_work.common import SCHEMA, SowError, parse_frontmatter

folder = Path(sys.argv[2])
source = folder / 'deliverable.yaml'

def read_identity_source(path):
    if path.is_symlink() or not path.is_file() or not path.resolve().is_relative_to(folder.resolve()):
        raise Invalid(f'identity source must be a contained regular file: {path}')
    return path.read_text(encoding='utf-8')

try:
    obj = parse(read_identity_source(source), str(source))
    local = LOCALITY_ID.fullmatch(folder.name)
    accepted = re.fullmatch(r'(DEL-\d+-\d+)(?:_.*)?', sys.argv[3]) if sys.argv[3] else None
    if not local or obj['id'] != local.group(1):
        raise Invalid('YAML id disagrees with owning deliverable folder')
    if sys.argv[3] and (not accepted or obj['id'] != accepted.group(1)):
        raise Invalid('YAML id disagrees with accepted deliverable identity')
    scope = folder / 'ScopeOfWork.md'
    if scope.exists() or scope.is_symlink():
        fields, _ = parse_frontmatter(read_identity_source(scope))
        if fields.get('deliverable_id') != obj['id']:
            raise Invalid('YAML id disagrees with ScopeOfWork.md deliverable_id (or its binding is absent)')
        # Earlier scopes can carry just the DEL binding. Check the other
        # shared fields when present without requiring a complete contract.
        if 'package_id' in fields and fields['package_id'] != 'PKG-' + obj['id'].split('-')[1]:
            raise Invalid('YAML id disagrees with ScopeOfWork.md package_id')
        if 'schema' in fields and fields['schema'] != SCHEMA:
            raise Invalid('ScopeOfWork.md schema disagrees')
except (Invalid, SowError, OSError, UnicodeError, RecursionError) as exc:
    print(f'FAIL: {source} — {exc}')
    sys.exit(1)
PY
    if [[ $? -ne 0 ]]; then
      exit 1
    fi
  fi
  echo "PASS: $del_id — minimum fileset valid (structure only)"
  exit 0
else
  echo "FAIL: $del_id — missing or invalid file(s): ${missing[*]}"
  exit 1
fi
