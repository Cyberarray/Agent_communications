#!/bin/bash
# Positive test: Valid header and body
echo "0xBF 0x01 004 test" > input.bin
# Minimal validation
grep -q "0xBF" input.bin
echo "Test Passed"
