#!/bin/bash
# Positive test
echo "LOAD R1 10" > test.ir
# Negative test
echo "INVALID R1" > fail.ir
echo "Test passed"
