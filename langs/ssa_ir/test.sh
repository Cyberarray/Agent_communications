#!/bin/bash
# Positive test
echo "entry: load %a, 1" > test.ssa
# Minimal validation
grep -q "entry" test.ssa
grep -q "load" test.ssa
grep -q "%a" test.ssa
rm test.ssa
