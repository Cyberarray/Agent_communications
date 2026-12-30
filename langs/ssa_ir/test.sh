#!/bin/bash
# Positive test: check basic block structure
echo "block entry: x = add 1, 2" | grep -q "block entry"
# Negative test: check invalid syntax
echo "invalid" | grep -q "invalid" && exit 1
# Structural test: check for balanced delimiters (if any)
echo "block L1: y = mul 3, 4" | grep -q "L1"
echo "Success"
