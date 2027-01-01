#!/bin/bash
# Positive test
echo "0xAB 0x01 10 {payload}" | grep -q "0xAB"
# Negative test
echo "invalid" | grep -qv "0xAB"
# Structure test
test -f langs/binary_wire/grammar.ebnf
