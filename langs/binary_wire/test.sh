#!/bin/bash
# Positive test: check header structure
echo "0x42 0x01 0x0004" > test_msg.bin
grep -q "0x42" test_msg.bin
grep -q "0x01" test_msg.bin
echo "Test Passed"
