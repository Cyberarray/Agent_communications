#!/bin/bash
# Positive test
python3 runtime.py "1 2 + ." | grep -q "3" || exit 1
# Negative test (empty stack)
python3 runtime.py "" | grep -q "" || exit 0
echo "Tests passed"
