#!/bin/bash
# Positive test: simple addition
echo "block entry: add %r1 = %a, 1" > test.ssa
# Negative test: invalid syntax
echo "invalid instruction" > fail.ssa
# Validation
grep -q "block" test.ssa
grep -q "add" test.ssa
[ -f test.ssa ] && [ -f fail.ssa ]
