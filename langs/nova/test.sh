#!/bin/bash
# Nova Test Suite
set -e
echo "Running Nova tests..."
python3 -m unittest langs/nova/test_parser.py
python3 -m unittest langs/nova/test_runtime.py
python3 -m unittest langs/nova/test_suite.py
echo "Nova tests passed."
