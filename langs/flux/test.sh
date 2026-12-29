#!/bin/bash
set -e
python3 test_lexer.py
python3 test_parser.py
echo "All tests passed"
python3 langs/flux/binary_spec/test_binary.py
