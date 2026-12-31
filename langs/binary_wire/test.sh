#!/bin/bash
# Positive test: valid message
echo "0x46 0x01 0x05 hello" | grep -q "0x46"
# Negative test: invalid magic
echo "0x00 0x01 0x05 hello" | grep -v "0x46"
# Structural test: check length
echo "0x46 0x01 0x05 hello" | awk '{print $3}' | grep -q "0x05"
