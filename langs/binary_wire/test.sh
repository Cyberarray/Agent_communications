#!/bin/bash
# Positive test: valid header and payload
echo "42010004DEADBEEF" | grep -qE "^4201[0-9A-F]{4}[0-9A-F]+$"
# Negative test: invalid magic
echo "FF010004DEADBEEF" | grep -qE "^4201[0-9A-F]{4}[0-9A-F]+$" && exit 1
# Negative test: invalid length
echo "420100G4DEADBEEF" | grep -qE "^4201[0-9A-F]{4}[0-9A-F]+$" && exit 1
exit 0
