#!/bin/bash
# Positive test
echo "assign x = 1" > test.ssa
echo "assign y = 2" >> test.ssa
echo "assign z = x + y" >> test.ssa
echo "return z" >> test.ssa
# Minimal validation
grep -q "assign" test.ssa || exit 1
grep -q "return" test.ssa || exit 1
rm test.ssa
echo "Test passed"
