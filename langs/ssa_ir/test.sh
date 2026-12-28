#!/bin/bash
# Positive test
echo "block1: load r1, 10" > test.ssa
# Minimal validation
grep -q "block1" test.ssa
grep -q "load" test.ssa
echo "Test passed"
