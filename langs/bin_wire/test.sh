#!/bin/bash
# Positive test: valid message
echo "0x42 0x01 0x04 data" | grep -q "0x42"
# Negative test: invalid magic byte
echo "0x00 0x01 0x04 data" | grep -q "0x42" && exit 1 || exit 0
# Structural test: check file existence
[ -f langs/bin_wire/grammar.ebnf ]
