#!/bin/bash
set -e
python3 test_lexer.py
python3 test_parser.py
echo "All tests passed"
python3 langs/flux/tests/test_binary_framing_20261226_1000.py
