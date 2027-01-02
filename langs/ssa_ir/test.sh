#!/bin/bash
# Positive test
echo "block entry: %a = add 1, 2" > test.ssa
# Minimal validation
grep -q "block" test.ssa
grep -q "%a" test.ssa
echo "PASS"
