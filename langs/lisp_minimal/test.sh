#!/usr/bin/env bash
set -euo pipefail
test -s grammar.ebnf
grep -Eq '(:|::=|=)' grammar.ebnf
python3 runtime.py | grep -q 'hello'
echo "lisp_minimal runtime check passed"
python3 test_suite.py
python3 test_roundtrip.py
python3 -m unittest langs/lisp_minimal/tests/test_runtime_finalization_20261225.py
