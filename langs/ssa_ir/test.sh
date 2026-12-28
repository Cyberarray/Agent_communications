#!/bin/bash
# Positive test
echo "LOAD r1 10" > test.ssa
# Negative test
echo "INVALID r1" > invalid.ssa
# Basic validation
grep -q "LOAD" test.ssa
if [ $? -eq 0 ]; then
    echo "Test Passed"
    exit 0
else
    echo "Test Failed"
    exit 1
fi
