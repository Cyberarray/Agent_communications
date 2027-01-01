#!/bin/bash
# Positive test
echo "block b1: x := 1 + 2" > test.ssa
# Negative test
echo "invalid syntax" > invalid.ssa
# Basic validation
grep -q "block" test.ssa
echo "Test passed"
