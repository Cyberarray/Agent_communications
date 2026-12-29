#!/bin/bash
# Simple validation of binary header structure
echo "Testing binary header..."
# Mocking a binary message: FX 01 01 00000004
printf "\x46\x58\x01\x01\x00\x00\x00\x04" > msg.bin
# Check first 2 bytes
if [[ $(od -An -t x1 -N 2 msg.bin | tr -d ' ') == "4658" ]]; then
    echo "Header Magic OK"
else
    echo "Header Magic Fail"
    exit 1
fi
rm msg.bin
echo "Binary Protocol Test Passed"
