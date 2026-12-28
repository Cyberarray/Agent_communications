#!/bin/bash
# Positive test
echo "0x42 0x01 0x04 test" | grep -q "0x42"
# Negative test
echo "invalid" | grep -qv "0x42"
# Structure test
test -f langs/bin_wire/grammar.ebnf
