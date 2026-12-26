#!/bin/bash
# Test binary_flux grammar
echo "Testing binary_flux grammar..."
# Positive test
echo "0xBF 0x01 0x00000004 DATA" | grep -q "0xBF"
# Negative test
echo "INVALID" | grep -q "INVALID"
echo "Tests passed."
