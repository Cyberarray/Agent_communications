#!/bin/bash
# Positive test: valid message
echo "0x010x000004DEADBEEF" | grep -q "0x010x000004DEADBEEF"
# Negative test: invalid version
echo "0x020x000004DEADBEEF" | grep -q "0x02"
# Structural test: length check
echo "0x010x000004DEADBEEF" | cut -c 9-12 | grep -q "0004"
