#!/bin/zsh
if [[ ${1:-} != --current || ${3:-} == (CAT|KTY)-* || ${5:-} == --memory ]]; then
  print -u2 "Legacy and DOMAIN creation is unsupported. Use --current PACKAGE_PATH DEL_ID NAME for a current deliverable."
  exit 2
fi
shift
if ! command -v -- "${PYTHON:-python3}" >/dev/null; then
  print -u2 "FAIL: Python 3 unavailable. Set PYTHON to an interpreter with PyYAML."
  exit 2
fi
exec "${PYTHON:-python3}" -B "${0:A:h}/current_locality.py" deliverable "$@"
