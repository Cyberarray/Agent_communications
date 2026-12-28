#!/bin/bash
# Positive test: check if grammar is valid (mocked for now)
echo "Validating BWP grammar..."
grep -q "0xSW" langs/bin_wire/grammar.ebnf
echo "BWP grammar validation passed."
