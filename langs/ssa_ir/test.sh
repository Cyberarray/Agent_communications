#!/bin/bash
# Positive test
echo "block b1: x = add 1, 2" | grep -q "block b1"
# Negative test
echo "invalid" | grep -q "block" && exit 1
exit 0
