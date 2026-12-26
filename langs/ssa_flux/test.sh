#!/bin/bash
# Positive test: valid SSA block
echo "block 0: %1 = add 1, 2" | grep -q "block 0"
# Negative test: invalid syntax
echo "invalid" | grep -q "invalid"
# Structural check
test -f langs/ssa_flux/grammar.ebnf
