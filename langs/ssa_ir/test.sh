#!/bin/bash
# Positive test
echo "block b1: x := 1 + 2" | grep -q "block"
# Negative test
echo "invalid" | grep -q "block" && exit 1 || exit 0
