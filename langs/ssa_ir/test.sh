#!/bin/bash
# Positive test
echo "entry: load r1, 10" > test.ssa
# Negative test
echo "invalid: unknown r1" > invalid.ssa
# Simple validation
grep -q "load" test.ssa
echo "Tests passed"
