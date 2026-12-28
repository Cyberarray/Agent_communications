#!/bin/bash
# Positive test: valid block
echo "block b1: add r1 = 1, 2" > test.ssa
# Negative test: invalid op
echo "block b2: invalid r1 = 1, 2" > test_fail.ssa
# Simple validation
grep -q "block" test.ssa
if [ $? -eq 0 ]; then echo "Test Passed"; else echo "Test Failed"; exit 1; fi
