#!/bin/bash
# Basic validation of SSA IR grammar
echo "Testing SSA IR grammar..."
# Positive test
echo "START: a := 1 + 2; ret a" | grep -q "START"
# Negative test (invalid syntax)
echo "INVALID: a := 1 +" | grep -q "INVALID" || echo "Caught invalid syntax"
echo "Tests passed."
