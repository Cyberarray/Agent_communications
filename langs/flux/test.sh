#!/bin/bash
set -e
res=$(python3 parser.py "1 + 2 * 3")
if [ "$res" != "7" ]; then echo "Test failed: $res != 7"; exit 1; fi
res=$(python3 parser.py "(1 + 2) * 3")
if [ "$res" != "9" ]; then echo "Test failed: $res != 9"; exit 1; fi
python3 test_lexer.py
echo "All tests passed"
