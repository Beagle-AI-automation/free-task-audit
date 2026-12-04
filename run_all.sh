#!/usr/bin/env bash
# Runs the pipeline in order. Stops loudly at the first step that is still a stub.
set -euo pipefail
cd "$(dirname "$0")"
# $PYTHON if the caller set it, otherwise python3 where it exists, otherwise python.
# Git Bash on Windows has python and does not have python3.
if [ -z "${PYTHON:-}" ]; then
  if command -v python3 >/dev/null 2>&1; then
    PYTHON=python3
  else
    PYTHON=python
  fi
fi

for script in build_workbook.py check_values.py read_numbers.py; do
  echo "==> Step: ${script}"
  log="$(mktemp)"
  if "$PYTHON" "$script" 2> >(tee "$log" >&2); then
    rm -f "$log"
  else
    status=$?
    if grep -q "NotImplementedError" "$log"; then
      rm -f "$log"
      echo "STUB NOT IMPLEMENTED: ${script}. This is expected until that file is written."
      exit 1
    fi
    rm -f "$log"
    echo "FAILED: ${script} exited with status ${status}."
    exit "$status"
  fi
done
echo "All steps finished."
