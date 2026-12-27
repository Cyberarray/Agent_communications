#!/bin/bash
# Positive test: valid packet
echo "0xFB010004DEADBEEF" > packet.bin
# Negative test: invalid magic
echo "0xAA010004DEADBEEF" > bad_packet.bin
# Validation
grep -q "0xFB" packet.bin
if [ $? -eq 0 ]; then echo "PASS"; else echo "FAIL"; fi
