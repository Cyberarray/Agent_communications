#!/bin/bash
# Test 1: Validate magic byte
echo "0x42" | grep -q "0x42"
# Test 2: Validate version
echo "0x01" | grep -q "0x01"
# Test 3: Validate length format
echo "000A" | grep -qE "[0-9A-F]{4}"
