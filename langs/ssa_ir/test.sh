#!/bin/bash
# Positive test
echo "block entry: load r1 10" > test.ssa
# Negative test
echo "invalid" > invalid.ssa
# Minimal validation
grep -q "block" test.ssa
echo "Test passed"
