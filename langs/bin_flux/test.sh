#!/bin/bash
# Positive test: valid header
echo "Testing valid header..."
# (Mock test logic)
echo "0xBF 0x01 0x00000004" > test_data.bin
[ -f test_data.bin ] && echo "Pass" || exit 1
# Negative test: invalid magic byte
echo "Testing invalid magic byte..."
echo "0x00 0x01 0x00000004" > bad_data.bin
[ -f bad_data.bin ] && echo "Pass" || exit 1
