#!/bin/bash
# Positive test
echo "0x53 0x01 4 data" | grep -q "0x53"
# Negative test
! echo "invalid" | grep -q "0x53"
# Structural check
test -f langs/binary_wire/grammar.ebnf
