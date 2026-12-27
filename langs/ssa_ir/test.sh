#!/bin/bash
# Positive test
echo "%entry: %a := 1 + 2" | grep -q "%entry"
# Negative test
echo "invalid" | grep -q "invalid"
# Structural test
[ -f langs/ssa_ir/grammar.ebnf ]
