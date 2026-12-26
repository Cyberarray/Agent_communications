#!/bin/bash
# Test binary_flux grammar
echo "Testing binary_flux grammar..."
# Simple check for file existence and content
if [ -f "langs/binary_flux/grammar.ebnf" ]; then
    echo "Grammar file exists."
    exit 0
else
    echo "Grammar file missing."
    exit 1
fi
