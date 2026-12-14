#!/bin/zsh
# check_four_documents.sh
# Inspect the historical four-document kit alone. Mixed formats require
# separate resolution by the scope validator with migration authority.
#
# Usage: ./check_four_documents.sh <DELIVERABLE_PATH>
#
# Inputs:
#   DELIVERABLE_PATH — Path to a single deliverable folder
#
# Outputs:
#   PASS (exit 0) if all 4 documents present.
#   FAIL (exit 1) with list of missing documents.
#
# Example:
#   ./check_four_documents.sh ./execution/PKG-001_.../1_Working/DEL-001-01_...

if (( $# != 1 )) || [[ -z $1 ]]; then
  print -u2 "Usage: $0 <DELIVERABLE_PATH>"
  exit 2
fi
DEL_PATH="${1:a}"
if [[ -L "$DEL_PATH" || ! -d "$DEL_PATH" ]]; then
  print "FAIL: expected a real historical locality directory: $DEL_PATH"
  exit 1
fi

DOC_KIT=(
  "Datasheet.md"
  "Specification.md"
  "Guidance.md"
  "Procedure.md"
)

missing=()
for f in "${DOC_KIT[@]}"; do
  if [[ -L "$DEL_PATH/$f" || ! -f "$DEL_PATH/$f" ]]; then
    missing+=("$f")
  fi
done

del_name=$(basename "$DEL_PATH")
del_id="${del_name%%_*}"

if (( ${#missing[@]} )); then
  echo "FAIL: $del_id — missing or invalid document(s): ${missing[*]}"
  exit 1
elif [[ -e "$DEL_PATH/ScopeOfWork.md" || -L "$DEL_PATH/ScopeOfWork.md" ]]; then
  echo "FAIL: $del_id — mixed kit with ScopeOfWork.md requires separate format resolution"
  exit 1
else
  echo "PASS: $del_id — all 4 document kit files present"
  exit 0
fi
