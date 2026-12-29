#!/bin/bash
# Positive test
echo "LOAD 1" | grep -q "LOAD"
# Negative test
echo "INVALID" | grep -q "INVALID" && exit 1
# Structural test
[ -f langs/ssa_ir/grammar.ebnf ]
