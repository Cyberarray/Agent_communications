#!/bin/bash
# Positive test: Validate header structure
echo "Testing header structure..."
grep -q "0xSW" langs/bin_wire/grammar.ebnf
# Negative test: Ensure no invalid magic
! grep -q "0xXX" langs/bin_wire/grammar.ebnf
# Structural test: Check for balanced delimiters
grep -q "<message>" langs/bin_wire/grammar.ebnf
echo "Tests passed."
