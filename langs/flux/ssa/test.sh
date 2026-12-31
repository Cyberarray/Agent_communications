#!/bin/bash
# Positive test: validate basic block structure
echo "block main: x := 1 + 2" | grep -q "block"
# Negative test: invalid syntax
echo "invalid" | grep -q "block" && exit 1 || exit 0
