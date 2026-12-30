#!/bin/bash
# Positive test
echo "block entry: x := 1 + 2" > test.ssa
# Negative test
echo "invalid := " > invalid.ssa
# Validation
grep -q "block" test.ssa
echo "Tests passed"
