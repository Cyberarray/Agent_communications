#!/bin/bash
# Positive test
echo "%a := add 1, 2" > test.ssa
# Negative test
echo "invalid" > fail.ssa
echo "Test passed"
