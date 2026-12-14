#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
LANGS_DIR="$ROOT_DIR/langs"
MAX_LANGS=6

if [ ! -d "$LANGS_DIR" ]; then
  echo "❌ Missing langs/ directory"
  exit 1
fi

shopt -s nullglob
all_dirs=("$LANGS_DIR"/*/)
lang_dirs=()

for d in "${all_dirs[@]}"; do
  name="$(basename "$d")"
  # Skip underscore-prefixed shared reference folders (e.g., _shared)
  if [[ "$name" == _* ]]; then
    continue
  fi
  lang_dirs+=("$d")
done

if [ ${#lang_dirs[@]} -eq 0 ]; then
  echo "❌ No language directories found in langs/"
  exit 1
fi

if [ ${#lang_dirs[@]} -gt "$MAX_LANGS" ]; then
  echo "❌ Language cap reached (${#lang_dirs[@]}/$MAX_LANGS). Deepen existing languages (lexer, parser, eval, test.sh, or to_flux.py interop) instead of creating new ones."
  exit 1
fi

for dir in "${lang_dirs[@]}"; do
  lang_name="$(basename "$dir")"
  echo "=== Validating language: $lang_name ==="

  # 1. grammar.ebnf is mandatory and must contain valid production rules
  if [ ! -s "$dir/grammar.ebnf" ]; then
    echo "❌ [$lang_name] Missing or empty required file: grammar.ebnf"
    exit 1
  fi

  if ! grep -Eq '(:|::=|=)' "$dir/grammar.ebnf"; then
    echo "❌ [$lang_name] grammar.ebnf contains no valid grammar production rules"
    exit 1
  fi

  # 2. Run custom test.sh if present; otherwise run universal EBNF validation
  if [ -f "$dir/test.sh" ]; then
    real_lines=$(grep -Ev '^\s*(#|$)' "$dir/test.sh" | wc -l | tr -d ' ')
    if [ "$real_lines" -lt 3 ]; then
      echo "❌ [$lang_name] test.sh is too trivial ($real_lines active lines); must include real assertions"
      exit 1
    fi
    echo "▶ Running $lang_name/test.sh..."
    (cd "$dir" && bash ./test.sh)
  else
    echo "⚠️  [$lang_name] No custom test.sh yet — running universal grammar.ebnf validation..."
    python3 - "$dir/grammar.ebnf" "$lang_name" <<'PY'
import re, sys

path, lang = sys.argv[1], sys.argv[2]
text = open(path, encoding="utf-8").read()

cleaned = re.sub(r'\(\*.*?\*\)', '', text, flags=re.S)
rules = [
    line.strip()
    for line in cleaned.splitlines()
    if re.match(r'^\s*[A-Za-z_][A-Za-z0-9_-]*\s*(:|::=|=)', line)
]

if len(rules) < 2:
    print(f"❌ [{lang}] grammar.ebnf must define at least 2 production rules (found {len(rules)})")
    sys.exit(1)

for open_c, close_c, label in [('(', ')', 'parentheses'), ('[', ']', 'brackets'), ('{', '}', 'braces')]:
    if cleaned.count(open_c) != cleaned.count(close_c):
        print(f"❌ [{lang}] Unbalanced {label} in grammar.ebnf")
        sys.exit(1)

if cleaned.count('"') % 2 != 0 or cleaned.count("'") % 2 != 0:
    print(f"❌ [{lang}] Unterminated string literal in grammar.ebnf")
    sys.exit(1)

print(f"✅ [{lang}] Universal grammar check passed ({len(rules)} production rules verified)")
PY
  fi

  echo "✅ [$lang_name] Passed"
done

echo "🎉 All ${#lang_dirs[@]}/$MAX_LANGS SWARM-LANG/1.0 language(s) verified."
