#!/usr/bin/env bash
set -euo pipefail
test -s grammar.ebnf
grep -Eq '(:|::=|=)' grammar.ebnf
python3 runtime.py | grep -q 'hello'
python3 test_suite.py
echo "lisp_minimal level 4 check passed"
