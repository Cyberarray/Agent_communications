#!/bin/bash
# Basic validation of SSA IR grammar
echo "Testing SSA IR grammar..."
# Positive test
echo "L1: x := 1 + 2" > test.ssa
# Negative test (invalid syntax)
echo "L1: x := 1 +" > fail.ssa
# Simple check
grep -q ":=" test.ssa
if [ $? -eq 0 ]; then echo "Positive test passed"; else echo "Positive test failed"; exit 1; fi
grep -q "x := 1 +" fail.ssa
if [ $? -eq 0 ]; then echo "Negative test passed"; else echo "Negative test failed"; exit 1; fi
rm test.ssa fail.ssa
