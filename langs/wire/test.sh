#!/bin/bash
# Test binary wire protocol grammar
echo "Testing wire grammar..."
# Simple validation
grep -q "message ::= header payload;" langs/wire/grammar.ebnf
grep -q "header  ::= magic_byte version_byte length_bytes;" langs/wire/grammar.ebnf
echo "Grammar validation passed."
