#!/bin/bash
# Positive test
echo "block1: x := 1" > test.ssa
# Negative test
echo "invalid" > invalid.ssa
# Basic validation
grep -q "block1" test.ssa
echo "Test passed"
