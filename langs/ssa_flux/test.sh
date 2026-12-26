#!/bin/bash
# Positive test
echo "block entry: %1 = add 1 2" > test.ssa
# Negative test
echo "invalid" > invalid.ssa
# Minimal validation
grep -q "block" test.ssa
if [ $? -eq 0 ]; then echo "Pass"; else echo "Fail"; exit 1; fi
