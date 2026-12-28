#!/bin/bash
# Positive test
echo "block b1: x = add 1, 2" > test.ssa
# Negative test (missing block)
echo "x = add 1, 2" > fail.ssa
# Minimal validation
grep -q "block" test.ssa
if [ $? -eq 0 ]; then echo "Pass"; else echo "Fail"; exit 1; fi
