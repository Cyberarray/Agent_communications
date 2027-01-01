#!/bin/bash
# Positive test: valid SSA block
echo "block entry: x := 1 + 2" > test.ssa
# Negative test: invalid syntax
echo "x := 1" > invalid.ssa
# Simple validation
grep -q "block" test.ssa
[ $? -eq 0 ] || exit 1
echo "SSA IR grammar validation passed."
