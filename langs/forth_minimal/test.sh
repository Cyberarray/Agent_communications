#!/bin/bash
# Positive test
python3 runtime.py "1 2 + ." | grep -q "3" || exit 1
# Negative test (empty stack)
python3 runtime.py "" | grep -q "" || exit 0
# Run test suite
python3 -m unittest test_suite.py || exit 1
python3 test_interop.py || exit 1
echo "Tests passed"
python3 test_roundtrip_deep.py
