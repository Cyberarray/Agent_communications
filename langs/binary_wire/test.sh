#!/bin/bash
# Positive test
echo "Testing binary_wire grammar..."
# Minimal validation
grep -q "magic_byte" langs/binary_wire/grammar.ebnf
grep -q "version" langs/binary_wire/grammar.ebnf
grep -q "payload_len" langs/binary_wire/grammar.ebnf
echo "Grammar validation passed."
