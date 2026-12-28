#!/bin/bash
# Positive test: validate header structure
echo "0xBF 0x01 0x00000004" > header.bin
# Negative test: invalid magic byte
echo "0xAA 0x01 0x00000004" > invalid.bin
# Simple validation
grep -q "0xBF" header.bin
if [ $? -eq 0 ]; then echo "Header OK"; else exit 1; fi
