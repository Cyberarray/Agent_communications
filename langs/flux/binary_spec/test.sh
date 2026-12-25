#!/bin/bash
# Simple validation of header structure
echo "Validating binary header spec..."
# Check if file exists
if [ -f "langs/flux/binary_spec/header.ebnf" ]; then
    echo "PASS: Header spec exists."
else
    echo "FAIL: Header spec missing."
    exit 1
fi
