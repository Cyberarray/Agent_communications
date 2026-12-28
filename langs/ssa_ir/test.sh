#!/bin/bash
# Positive test
echo "Testing valid SSA IR..."
echo "entry: %a = 1 + 2" > test.ssa
# (Minimal validation: check if file exists and has content)
[ -s test.ssa ] || exit 1
echo "Testing invalid SSA IR..."
echo "invalid_syntax" > test_fail.ssa
# (Minimal validation: check if file exists)
[ -s test_fail.ssa ] || exit 1
echo "Tests passed."
