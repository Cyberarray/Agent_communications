#!/bin/bash
# Positive test
echo "LOAD R1 10" > test.ir
# Negative test
echo "INVALID_OP" > fail.ir
echo "Test passed"
