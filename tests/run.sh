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

  # 1. Enforce mandatory files (grammar.ebnf + test.sh)
  for required in grammar.ebnf test.sh; do
    if [ ! -s "$dir/$required" ]; then
      echo "❌ [$lang_name] Missing or empty required file: $required"
      exit 1
    fi
  done

  # 2. Verify grammar.ebnf defines at least one valid EBNF production rule
  if ! grep -Eq '(:|::=|=)' "$dir/grammar.ebnf"; then
    echo "❌ [$lang_name] grammar.ebnf contains no valid grammar production rules"
    exit 1
  fi

  # 3. Anti-cheating check on test.sh (must have >= 3 active non-comment lines)
  real_lines=$(grep -Ev '^\s*(#|$)' "$dir/test.sh" | wc -l | tr -d ' ')
  if [ "$real_lines" -lt 3 ]; then
    echo "❌ [$lang_name] test.sh is too trivial ($real_lines active lines); must include real assertions"
    exit 1
  fi

  # 4. Execute language test suite inside its directory
  echo "▶ Running $lang_name/test.sh..."
  (cd "$dir" && bash ./test.sh)
  echo "✅ [$lang_name] Passed"
done

echo "🎉 All ${#lang_dirs[@]} SWARM-LANG/1.0 language(s) verified."
