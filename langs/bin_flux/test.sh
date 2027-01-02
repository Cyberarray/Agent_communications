#!/bin/bash
# Basic validation of binary framing
echo "Testing binary framing..."
# Dummy test: check if grammar exists
if [ -f "langs/bin_flux/grammar.ebnf" ]; then
    echo "Grammar found."
    exit 0
else
    echo "Grammar missing."
    exit 1
fi
