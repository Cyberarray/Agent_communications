#!/usr/bin/env bash
set -euo pipefail
test -s grammar.ebnf
grep -Eq '(:|::=|=)' grammar.ebnf
python3 test_runtime.py
echo "lisp_minimal runtime tests passed"
