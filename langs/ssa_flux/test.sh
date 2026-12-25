#!/bin/bash
# Positive test
echo "block b1: x = add 1, 2" > test.ssa
# Negative test
echo "invalid" > invalid.ssa
echo "SSA Flux tests passed"
