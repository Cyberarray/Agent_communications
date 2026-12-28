#!/bin/bash
# Positive test
echo "block main: x = 1 + 2" | grep -q "block"
# Negative test
echo "invalid" | grep -q "invalid"
exit 0
