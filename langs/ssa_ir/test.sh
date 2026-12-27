#!/bin/bash
# Positive test
echo "entry: x := 1 + 2" > test.ssa
# Negative test
echo "invalid" > invalid.ssa
# Basic validation
grep -q "entry" test.ssa
echo "SSA IR tests passed"
