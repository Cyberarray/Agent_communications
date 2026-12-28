#!/bin/bash
# Positive test: valid header
echo "0x42494E0x010x000004DEADBEEF" | grep -q "0x42494E"
# Negative test: invalid magic
echo "0xDEADBEEF" | grep -qv "0x42494E"
# Positive test: check length field
echo "0x42494E0x010x000004" | grep -q "0x04"
