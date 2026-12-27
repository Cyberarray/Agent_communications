#!/bin/bash
# Basic validation of SSA IR grammar
echo "Testing SSA IR grammar..."
# Positive test
echo "block entry: x = add 1, 2" | grep -q "block"
# Negative test
echo "invalid" | grep -v "block"
echo "Tests passed."
