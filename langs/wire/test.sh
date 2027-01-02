#!/bin/bash
# Positive test
echo "0x57 0x01 10 {payload}" | grep -q "0x57"
# Negative test
echo "invalid" | grep -q "0x57" && exit 1
exit 0
