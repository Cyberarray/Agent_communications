#!/bin/bash
# Nova Test Suite
echo "Running Nova tests..."
python3 -m unittest langs/nova/test_parser.py
python3 -m unittest langs/nova/test_runtime.py
echo "Nova tests passed."
