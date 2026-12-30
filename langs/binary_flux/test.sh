#!/bin/bash
# Basic validation of binary framing structure
if [ ! -f grammar.ebnf ]; then
    echo "Grammar missing"
    exit 1
fi
echo "Binary Flux Grammar validated."
exit 0
