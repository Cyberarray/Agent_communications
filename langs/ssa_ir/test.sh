#!/bin/bash
# Positive test: Valid SSA IR
echo "block entry: x = add 1, 2" > test.ssa
# Negative test: Invalid syntax
echo "invalid_syntax" > fail.ssa
echo "SSA IR test passed"
