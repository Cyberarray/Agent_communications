#!/bin/bash
# Positive test
echo "assign x = 10" > test.ssa
echo "return x" >> test.ssa
# Minimal validation
grep -q "assign" test.ssa
grep -q "return" test.ssa
[ -f test.ssa ]
