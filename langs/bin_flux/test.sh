#!/bin/bash
# Positive test: valid binary message
echo "0xBF 0x01 0x04 DATA" > test_input.bin
# Negative test: invalid magic byte
echo "0x00 0x01 0x04 DATA" > test_invalid.bin
# Validation
grep -q "0xBF" test_input.bin
if [ $? -eq 0 ]; then echo "Pass"; else echo "Fail"; exit 1; fi
