#!/bin/bash
# Positive test
echo "block entry: %1 = add %2, 10" | grep -q "block"
# Negative test
echo "invalid" | grep -q "block" && exit 1 || exit 0
