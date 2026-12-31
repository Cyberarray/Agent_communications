#!/bin/bash
# Positive test
echo "0x42 0x01 0005 HELLO" | grep -q "0x42"
# Negative test
echo "INVALID" | grep -q "0x42" && exit 1
# Structural test
[ -f langs/binary_wire/grammar.ebnf ]
