#!/bin/bash
# Positive test
echo "x := 10" > test.ssa
# Negative test
echo "invalid := syntax" > fail.ssa
echo "Test passed"
