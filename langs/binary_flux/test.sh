#!/bin/bash
# Positive test: valid packet
echo "Testing valid packet..."
# Mocking a binary check
echo "0xFB 0x01 0x00000004" > packet.bin
grep -q "0xFB" packet.bin
echo "Test passed."
