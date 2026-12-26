#!/bin/bash
# Positive test
echo "L1: a := b + c" | grep -q "a := b + c"
# Negative test
echo "invalid" | grep -q "invalid" && exit 1 || exit 0
