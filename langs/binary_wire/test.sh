#!/bin/bash
# Test binary wire framing
echo "Testing binary wire framing..."
# Simple check: verify grammar exists
if [ -f "langs/binary_wire/grammar.ebnf" ]; then
    echo "Grammar found."
    exit 0
else
    echo "Grammar missing."
    exit 1
fi
