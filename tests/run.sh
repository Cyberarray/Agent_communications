#!/usr/bin/env bash
set -euo pipefail

echo "[CI] Validating STATE.json..."
python3 -c "import json; d = json.load(open('STATE.json')); assert isinstance(d, dict)"

mkdir -p langs
for lang_dir in langs/*/; do
  [ -e "$lang_dir" ] || break
  if [ -f "${lang_dir}test.sh" ]; then
    echo "[CI] Running tests for ${lang_dir}..."
    chmod +x "${lang_dir}test.sh"
    (cd "$lang_dir" && bash test.sh)
  fi
done

echo "SWARM_TESTS_OK"
exit 0
