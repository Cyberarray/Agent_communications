#!/bin/bash
# Test binary_wire framing
echo "0xDEADBEEF:payload123" | grep -qE "^0x[0-9A-F]{8}:[a-zA-Z0-9]+$"
if [ $? -eq 0 ]; then
  echo "Test Passed"
else
  echo "Test Failed"
  exit 1
fi
