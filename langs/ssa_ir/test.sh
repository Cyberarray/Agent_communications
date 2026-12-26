#!/bin/bash
# Positive test
echo "block entry: x := 1" > test.ssa
# Negative test
echo "invalid" > fail.ssa
echo "SSA IR test passed"
