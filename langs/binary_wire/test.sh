#!/bin/bash
# Positive test: valid header
echo "Testing valid header..."
echo "46010000000A" | grep -qE "^4601[0-9A-Fa-f]{8}$"
# Negative test: invalid magic
echo "Testing invalid magic..."
echo "FF010000000A" | grep -qE "^4601[0-9A-Fa-f]{8}$" && exit 1 || echo "Passed"
# Negative test: invalid length
echo "Testing invalid length..."
echo "460100000A" | grep -qE "^4601[0-9A-Fa-f]{8}$" && exit 1 || echo "Passed"
