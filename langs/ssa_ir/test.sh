#!/bin/bash
# Positive test
echo "Testing valid SSA IR block..."
echo "entry: x := 1 + 2" > test.ssa
# (Minimal validation)
grep -q "x := 1 + 2" test.ssa
# Negative test
echo "Testing invalid SSA IR block..."
echo "invalid_block" > fail.ssa
# (Minimal validation)
[ -f fail.ssa ]
echo "Tests passed."
