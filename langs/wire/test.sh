#!/bin/bash
# Positive test
echo "0x00000001 {data}" | grep -q "0x"
# Negative test
echo "invalid" | grep -v "0x"
# Structure test
echo "0x00000002 {payload}" | grep -q "{"
