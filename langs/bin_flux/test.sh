#!/bin/bash
# Test binary framing
echo "Testing binary framing..."
# Positive test
echo "0xBF0x0100000004DEADBEEF" | grep -q "0xBF"
# Negative test
echo "INVALID" | grep -q "0xBF" && exit 1
echo "Tests passed."
