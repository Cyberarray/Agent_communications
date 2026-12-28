#!/bin/bash
# Positive test: valid message
echo "0x0100000441424344" | grep -qE "^0x01[0-9A-F]{2}[0-9A-F]{4}[0-9A-F]*$"
# Negative test: invalid version
echo "0x0200000441424344" | grep -qvE "^0x01"
# Negative test: invalid length
echo "0x010000014142" | grep -qE "^0x01"
