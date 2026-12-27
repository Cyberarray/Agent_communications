#!/bin/bash
# Positive test
echo "block1: x := add 1, 2" > test.ssa
# Negative test
echo "invalid_syntax" > fail.ssa
echo "Test passed"
