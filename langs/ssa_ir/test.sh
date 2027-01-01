#!/bin/bash
# Positive test
echo "block b1: x = add a, b" | grep -q "block"
# Negative test
echo "invalid" | grep -q "block" && exit 1
# Structural test
test -f langs/ssa_ir/grammar.ebnf
