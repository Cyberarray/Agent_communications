#!/bin/bash
# Positive test
echo "53010004DEADBEEF" | grep -qE "^5301[0-9A-F]{4}[0-9A-F]+$"
# Negative test
echo "00000000" | grep -qE "^5301[0-9A-F]{4}[0-9A-F]+$" && exit 1
# Validation test
echo "53010002AA55" | grep -qE "^5301[0-9A-F]{4}[0-9A-F]+$"
echo "Test Passed"
