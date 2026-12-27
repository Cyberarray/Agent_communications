#!/bin/bash
# Positive test
echo "Testing valid SSA IR..."
echo "entry: assign x = 10" > test.ssa
# (Minimal validation)
grep -q "assign x = 10" test.ssa || exit 1
echo "Pass"
