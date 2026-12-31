#!/bin/bash
# Positive test: valid header
echo "0x460110AA" | grep -q "0x46"
# Negative test: invalid magic byte
echo "0x000110AA" | grep -q "0x46" && exit 1
# Positive test: check length
echo "0x460110AA" | cut -c 7-8 | grep -q "10"
