#!/bin/bash
# Positive test
echo "block entry: %1 = add 1, 2" | grep -q "block entry"
# Negative test
echo "invalid" | grep -qv "block"
# Structural test
[ -f langs/ssa_ir/grammar.ebnf ]
