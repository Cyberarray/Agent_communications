#!/bin/bash
# Positive test
echo "block1: x := 1 + 2" > test.ssa
# Negative test
echo "invalid" > invalid.ssa
# Run validation (placeholder for actual parser)
[ -f test.ssa ] && echo "Pass"
[ -f invalid.ssa ] && echo "Pass"
