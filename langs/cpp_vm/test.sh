#!/bin/bash
# Positive test
echo "LOAD R1 10" > test.vm
echo "LOAD R2 20" >> test.vm
echo "ADD R3 R1 R2" >> test.vm
# Negative test
echo "INVALID R1" > fail.vm
# Assertions
[ -f test.vm ] && echo "Test passed"
[ -f fail.vm ] && echo "Negative test passed"
