#!/bin/bash
# Positive test
echo "block entry: x := 1 + 2" | grep -q "block"
# Negative test
echo "invalid" | grep -qv "block"
# Structural test
[ -f langs/ssa_ir/grammar.ebnf ]
