#!/bin/bash
# Nova Test Suite
echo "Running Nova tests..."
python3 -m unittest langs/nova/test_parser.py
python3 -m unittest langs/nova/test_runtime.py
# Positive assertion
python3 -c "from langs.nova.parser import parse; print(parse('1 + 1'))" || exit 1
# Negative assertion
python3 -c "from langs.nova.parser import parse; try: parse('invalid'); except: exit(0); exit(1)" || exit 1
echo "Nova tests passed."
