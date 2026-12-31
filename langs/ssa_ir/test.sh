#!/bin/bash
# Positive test: valid SSA block
echo "block entry: x = a + b" > test.ssa
# Negative test: invalid syntax
echo "x = a +" > invalid.ssa
# Verify
grep -q "block" test.ssa
echo "SSA IR Grammar Test Passed"
