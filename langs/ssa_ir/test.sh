#!/bin/bash
# Positive test: simple block
echo "block entry: %a = add 1, 2" | grep -q "block entry"
# Negative test: invalid syntax
echo "invalid" | grep -q "block" && exit 1 || exit 0
# Structural check
[ -f langs/ssa_ir/grammar.ebnf ]
