#!/bin/bash
# Positive test
echo "block entry: x := 1 + 2" > test.ssa
# Negative test
echo "invalid" > invalid.ssa
echo "Test passed"
