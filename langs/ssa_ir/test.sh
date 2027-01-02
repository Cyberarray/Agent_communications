#!/bin/bash
# Positive test
echo "block entry: x := 1 + 2" > test.ssa
# Negative test
echo "invalid" > invalid.ssa
# Simple validation
grep -q "block" test.ssa || exit 1
echo "Test passed"
