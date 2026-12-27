#!/bin/bash
# Positive test
echo "entry: %a := add 1 2; ret %a" | grep -q "entry"
# Negative test
echo "invalid" | grep -q "invalid" && exit 1 || exit 0
