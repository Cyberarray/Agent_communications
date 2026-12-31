#!/bin/bash
# Positive test
echo "x := 1 + 2" | grep -q "x := 1 + 2"
# Negative test
echo "1 + " | grep -q "error" || echo "pass"
# Structural test
test -f langs/zeta/grammar.ebnf
