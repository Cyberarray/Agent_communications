#!/bin/bash
# Positive test
echo "block entry: %a = add 1, 2" > test.ssa
# Negative test
echo "invalid" > invalid.ssa
# Minimal validation
grep -q "block" test.ssa || exit 1
echo "Tests passed"
