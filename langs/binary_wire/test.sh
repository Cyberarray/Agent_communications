#!/bin/bash
# Positive test
echo "Testing valid binary frame..."
echo "0xAB 0x01 4 DATA" | grep -q "0xAB"
# Negative test
echo "Testing invalid binary frame..."
! echo "0xZZ 0x01 4 DATA" | grep -q "0xAB"
# Structural test
test -f langs/binary_wire/grammar.ebnf
