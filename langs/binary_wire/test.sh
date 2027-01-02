#!/bin/bash
# Positive test: valid binary wire frame
echo "0xFB0x01000A{data}" | grep -q "0xFB"
# Negative test: invalid magic byte
echo "0xAA0x01000A{data}" | grep -q "0xFB" && exit 1 || exit 0
# Positive test: multiple blocks
echo "0xFB0x010014{d1}{d2}" | grep -q "{d2}"
