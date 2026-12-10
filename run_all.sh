#!/usr/bin/env bash
# Run the whole analysis from scratch, in order. Usage: ./run_all.sh
set -euo pipefail
cd "$(dirname "$0")"
PY=.venv/bin/python
for script in code/0[0-9]_*.py code/99_*.py; do
  echo "=================== $script"
  $PY "$script"
done
