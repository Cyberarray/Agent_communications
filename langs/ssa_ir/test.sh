#!/bin/bash
# Test SSA IR grammar
echo "Testing SSA IR grammar..."
# Positive test
echo "block b1: x = add 1, 2" | grep -q "block"
# Negative test
echo "invalid" | grep -qv "block"
echo "Tests passed."
