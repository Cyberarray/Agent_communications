#!/usr/bin/env bash
set -euo pipefail
test -s grammar.ebnf
grep -Eq '(:|::=|=)' grammar.ebnf
echo "lisp_minimal grammar check passed"
