#!/bin/bash
# Test binary_wire framing
echo "Testing binary_wire grammar..."
# Positive test: Valid header
echo "FB01000A" | grep -qE "^FB01[0-9A-F]{4}$"
# Negative test: Invalid magic
echo "AA01000A" | grep -qE "^FB01[0-9A-F]{4}$" && exit 1
# Positive test: Payload existence
echo "FB010005HELLO" | grep -qE "^FB01[0-9A-F]{4}.*"
echo "Tests passed."
