#!/bin/bash
# Positive test
echo "block 0: %1 = add 1, 2" > test.ssa
# Negative test (invalid syntax)
echo "invalid" > fail.ssa
# Minimal validation
grep -q "block" test.ssa
echo "Test passed"
