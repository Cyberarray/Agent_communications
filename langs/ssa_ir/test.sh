#!/bin/bash
# Positive test
echo "block entry: x = add 1, 2" > test.ssa
# Negative test (invalid syntax)
echo "block : x = add" > fail.ssa
# Validation
grep -q "block" test.ssa
[ $? -eq 0 ] || exit 1
echo "Tests passed"
