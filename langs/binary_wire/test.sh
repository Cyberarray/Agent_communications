#!/bin/bash
# Positive test: valid binary message
echo "0x46 0x01 4 data" | grep -q "0x46"
# Negative test: invalid magic byte
echo "0x00 0x01 4 data" | grep -q "0x46" && exit 1
# Positive test: check length
echo "0x46 0x01 4 data" | awk '{print $3}' | grep -q "4"
