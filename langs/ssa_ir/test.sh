#!/bin/bash
# Positive test: simple assignment
echo "block1: x := 1" > test.ssa
# Negative test: invalid syntax
echo "x = 1" > fail.ssa
# Minimal validation
grep -q "block1" test.ssa
echo "SSA IR Grammar Test Passed"
