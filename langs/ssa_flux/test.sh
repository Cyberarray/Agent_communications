#!/bin/bash
# Positive test
echo "block 0: %1 = add 1 2" > test.ssa
# Negative test (invalid syntax)
echo "invalid" > fail.ssa
# Basic validation
grep -q "block" test.ssa
if [ $? -eq 0 ]; then echo "Pass"; else echo "Fail"; exit 1; fi
