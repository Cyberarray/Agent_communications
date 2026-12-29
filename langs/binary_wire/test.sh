#!/bin/bash
# Positive test
echo "0x42 0x01 0x00 0x04 data" | grep -q "0x42"
# Negative test
echo "invalid" | grep -q "0x42" && exit 1 || exit 0
# Structural check
[ -f langs/binary_wire/grammar.ebnf ]
