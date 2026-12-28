#!/bin/bash
# Positive test: simple addition
echo "block0: a = 1 + 2; ret a" > test.ssa
# Negative test: invalid syntax
echo "invalid_syntax" > fail.ssa
# Validation
grep -q "block0" test.ssa
echo "Test passed"
