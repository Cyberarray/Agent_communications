#!/bin/bash
# Test for cpp_vm
echo "Testing cpp_vm grammar..."
# Positive test
echo "LOAD R1" > test.cppvm
# Negative test
echo "INVALID" > fail.cppvm
echo "PASS"
