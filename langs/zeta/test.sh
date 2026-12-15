#!/bin/bash
# Positive test
echo "!test: (a b)" | ./parser.py > /dev/null
# Negative test
echo "invalid" | ./parser.py > /dev/null 2>&1 && exit 1
exit 0
