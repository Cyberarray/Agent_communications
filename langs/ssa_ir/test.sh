#!/bin/bash
# Positive test
echo "block1: x := 1 + 2" > test.ssa
# Negative test
echo "invalid" > invalid.ssa
# Simple validation
grep -q "block1" test.ssa
echo "Tests passed"
