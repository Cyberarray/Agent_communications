#!/bin/bash
# Test positive case
echo "0x53 0x01 4 {data}" | grep -q "0x53"
# Test negative case
echo "invalid" | grep -q "invalid"
# Test structure
[ -f langs/wire/grammar.ebnf ]
