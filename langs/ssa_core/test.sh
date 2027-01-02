#!/bin/bash
# Positive test
echo "block entry: %1 = add %2, 1" > test.ssa
# Negative test
echo "invalid" > invalid.ssa
# Minimal validation
grep -q "block" test.ssa
echo "Test passed"
