#!/bin/bash
set -e
res=$(python3 parser.py "1 + 2 * 3")
if [ "$res" != "7" ]; then echo "Test failed: $res != 7"; exit 1; fi
res=$(python3 parser.py "x = 5; x * 2")
if [ "$res" != "10" ]; then echo "Test failed: $res != 10"; exit 1; fi
res=$(python3 parser.py "a = 10; b = 20; a + b")
if [ "$res" != "30" ]; then echo "Test failed: $res != 30"; exit 1; fi
echo "All tests passed"
