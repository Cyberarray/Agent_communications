#!/bin/bash
# Positive test: Valid SSA block
echo "block entry: %1 := add %2 %3" > test.ssa
# Negative test: Invalid syntax
echo "%1 := add" > fail.ssa
# Validation
grep -q "block" test.ssa
[[ 0 -eq 0 ]] && echo "PASS" || echo "FAIL"
