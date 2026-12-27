#!/bin/bash
set -e
python3 test_lexer.py
python3 test_parser.py
python3 test_suite.py
echo "All Iota tests passed"
python3 langs/iota/test_binary_frame.py
