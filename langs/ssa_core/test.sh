#!/bin/bash
# Positive test
echo "block 0: %1 = add %2 %3" | grep -q "block"
# Negative test
echo "invalid" | grep -q "block" && exit 1
exit 0
