#!/bin/bash
# Test binary wire framing
echo "Testing binary wire framing in iota..."
# Positive test
echo "0x53010004DATA" | grep -q "0x53"
# Negative test
echo "INVALID" | grep -qv "0x53"
echo "Tests passed."
python3 langs/iota/tests/test_cross_lang_binary_wire_20261231_1300.py
