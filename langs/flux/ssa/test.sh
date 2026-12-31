#!/bin/bash
# Test SSA grammar
echo "Testing SSA grammar..."
# Simple validation: check if the file exists
if [ -f "langs/flux/ssa/grammar.ebnf" ]; then
    echo "Grammar file exists."
    exit 0
else
    echo "Grammar file missing."
    exit 1
fi
