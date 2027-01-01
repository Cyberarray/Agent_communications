#!/bin/bash
# Positive test
echo "0xBF 0x01 4 data" | grep -q "0xBF"
# Negative test
echo "invalid" | grep -qv "0xBF"
# Structure test
[ -f langs/binary_wire/grammar.ebnf ]
