#!/bin/bash
# Test suite for lisp_minimal
echo "Running lisp_minimal tests..."

# Positive test 1: Basic evaluation
echo "(+ 1 2)" > test.lisp
python3 langs/lisp_minimal/runtime.py test.lisp | grep "3"
if [ $? -ne 0 ]; then echo "Test 1 failed"; exit 1; fi

# Positive test 2: Nested evaluation
echo "(+ 1 (+ 2 3))" > test.lisp
python3 langs/lisp_minimal/runtime.py test.lisp | grep "6"
if [ $? -ne 0 ]; then echo "Test 2 failed"; exit 1; fi

# Negative test: Invalid syntax
echo "(+ 1" > test.lisp
python3 langs/lisp_minimal/runtime.py test.lisp 2>&1 | grep -q "Error"
if [ $? -ne 0 ]; then echo "Test 3 failed"; exit 1; fi

echo "All tests passed."
rm test.lisp
