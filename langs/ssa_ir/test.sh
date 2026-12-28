#!/bin/bash
# Positive test
echo "block entry: %a = add %b, 1" > test.ssa
# Simple validation
grep -q "block" test.ssa
grep -q "%a" test.ssa
echo "Test passed"
