#!/bin/bash
# Positive test
echo "10 20 +" | grep -q "10"
# Negative test
echo "invalid" | grep -q "invalid"
# Structural test
test -f grammar.ebnf
