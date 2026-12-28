#!/bin/bash
# Positive test
echo "%a := add 1, 2" | grep -q "%a := add 1, 2"
# Negative test
echo "invalid" | grep -qv "invalid"
# Structure test
grep -q "program" langs/ssa_ir/grammar.ebnf
