#!/bin/bash
# Positive test: valid header and payload
echo "53010004DEADBEEF" | grep -qE "^5301[0-9A-F]{4}[0-9A-F]+$"
# Negative test: invalid magic byte
echo "FF010004DEADBEEF" | grep -qE "^5301[0-9A-F]{4}[0-9A-F]+$" && exit 1
# Negative test: invalid length
echo "5301ZZZZDEADBEEF" | grep -qE "^5301[0-9A-F]{4}[0-9A-F]+$" && exit 1
echo "Tests passed"
