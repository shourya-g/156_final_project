#!/usr/bin/env bash
# Run the whole analysis from scratch, in order. Usage: ./run_all.sh
set -euo pipefail
cd "$(dirname "$0")"
PY=.venv/bin/python
for script in code/0[0-9]_*.py code/99_*.py; do
  echo "=================== $script"
  $PY "$script"
done

# Keep the report's copies of the code (appendix) and figures in sync; upload report/ to Overleaf.
cp code/*.py report/code/
cp output/figures/*.pdf report/figures/
echo "Copied code and figures into report/"
