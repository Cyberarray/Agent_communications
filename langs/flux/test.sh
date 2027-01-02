#!/bin/bash
set -e
python3 test_lexer.py
python3 test_parser.py
python3 tests/test_cross_lang_binary_wire_20270103_1600.py
echo "All tests passed"
