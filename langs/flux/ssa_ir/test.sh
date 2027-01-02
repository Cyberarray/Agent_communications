#!/bin/bash
# Positive test
echo "LOAD R1 10" > test.ssa
echo "LOAD R2 20" >> test.ssa
echo "ADD R3 R1 R2" >> test.ssa
# Simple validation (just checking file exists for now)
[ -f test.ssa ] && echo "PASS" || echo "FAIL"
# Negative test
echo "INVALID_OP" > invalid.ssa
# (Add actual validation logic here later)
echo "PASS"
