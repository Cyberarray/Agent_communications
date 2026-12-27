#!/bin/bash
# Positive test
echo "L1: x := 1 + 2" > test.ssa
# Negative test
echo "invalid" > fail.ssa
# Validation
grep -q ":=" test.ssa
if [ $? -eq 0 ]; then echo "Pass"; else echo "Fail"; fi
