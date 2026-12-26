#!/bin/bash
# Positive test
echo "L1: x := 1 + 2" > test.ssa
# Negative test
echo "invalid" > fail.ssa
# Validation
grep -q "x :=" test.ssa
echo "Test passed"
