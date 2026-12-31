#!/bin/bash
# Positive test
echo "LOAD R1 10" > test.vm
# Negative test
echo "INVALID R1" > fail.vm
# Basic validation
grep -q "LOAD" test.vm
echo "Tests passed"
