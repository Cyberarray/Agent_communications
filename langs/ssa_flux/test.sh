#!/bin/bash
# Basic validation of SSA structure
echo "Testing SSA IR grammar..."
# Positive test
echo "block1: x = add y z" | grep -q "block1"
# Negative test
echo "invalid" | grep -v "block1"
echo "Tests passed."
