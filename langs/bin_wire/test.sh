#!/bin/bash
# Positive test: valid header and payload
echo "Testing valid message..."
echo -e "\x46\x01\x00\x05hello" > test.bin
# Minimal validation: check file size
[ $(wc -c < test.bin) -eq 9 ] || exit 1
echo "Test passed."
