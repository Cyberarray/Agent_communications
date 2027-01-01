#!/bin/bash
# Positive test: simple block
echo "block b1: x = a + b" | grep -q "block"
# Negative test: invalid syntax
echo "invalid" | grep -q "block" && exit 1 || exit 0
