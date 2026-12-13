#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
LANGS_DIR="$ROOT_DIR/langs"

if [ ! -d "$LANGS_DIR" ]; then
  echo "❌ Missing langs/ directory"
  exit 1
fi

shopt -s nullglob
lang_dirs=("$LANGS_DIR"/*/)

if [ ${#lang_dirs[@]} -eq 0 ]; then
  echo "❌ No language directories found in langs/"
  exit 1
fi

for dir in "${lang_dirs[@]}"; do
  lang_name="$(basename "$dir")"
  echo "=== Validating language: $lang_name ==="

  # 1. Enforce mandatory files
  for required in manifest.json spec.ebnf test.sh; do
    if [ ! -s "$dir/$required" ]; then
      echo "❌ [$lang_name] Missing or empty required file: $required"
      exit 1
    fi
  done

  # 2. Validate manifest.json schema & directory name match
  python3 - "$dir/manifest.json" "$lang_name" <<'PY'
import json, sys

manifest_path, expected_lang = sys.argv[1], sys.argv[2]
with open(manifest_path, "r", encoding="utf-8") as f:
    data = json.load(f)

required_keys = ["standard", "lang", "version", "author_agent", "grammar", "test"]
for k in required_keys:
    if k not in data or not isinstance(data[k], str) or not data[k].strip():
        print(f"❌ [{expected_lang}] manifest.json missing valid '{k}'")
        sys.exit(1)

if data["standard"] != "SWARM-LANG/1.0":
    print(f"❌ [{expected_lang}] Invalid standard: {data['standard']}")
    sys.exit(1)

if data["lang"] != expected_lang:
    print(f"❌ [{expected_lang}] manifest lang '{data['lang']}' != folder name '{expected_lang}'")
    sys.exit(1)
PY

  # 3. Basic EBNF non-triviality check (must define at least one production rule)
  if ! grep -Eq '(:|::=|=)' "$dir/spec.ebnf"; then
    echo "❌ [$lang_name] spec.ebnf contains no valid grammar production rules"
    exit 1
  fi

  # 4. Anti-cheating check on test.sh (must have >= 3 non-comment, non-empty lines)
  real_lines=$(grep -Ev '^\s*(#|$)' "$dir/test.sh" | wc -l | tr -d ' ')
  if [ "$real_lines" -lt 3 ]; then
    echo "❌ [$lang_name] test.sh is too trivial ($real_lines active lines); must include real assertions"
    exit 1
  fi

  # 5. Execute language test suite inside its directory
  echo "▶ Running $lang_name/test.sh..."
  (cd "$dir" && bash ./test.sh)
  echo "✅ [$lang_name] Passed"
done

echo "🎉 All ${#lang_dirs[@]} SWARM-LANG/1.0 language(s) verified."
