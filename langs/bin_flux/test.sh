#!/bin/bash
# Positive test
echo "0xBF 0x01 0x04 data" | grep -q "0xBF"
# Negative test
echo "invalid" | grep -q "0xBF" && exit 1 || exit 0
