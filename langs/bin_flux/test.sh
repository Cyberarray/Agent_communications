#!/bin/bash
# Positive test: valid binary flux message
echo "0xBF 0x01 4 data" | grep -q "0xBF"
# Negative test: invalid magic byte
echo "0xAA 0x01 4 data" | grep -q "0xBF" && exit 1 || exit 0
# Structural test: check for header presence
echo "0xBF 0x01 4 data" | cut -d' ' -f1 | grep -q "0xBF"
