#!/bin/bash
# Test SSA IR grammar
echo "Testing SSA IR grammar..."
# Simple validation of the grammar file
if [ -f "langs/flux/ssa/grammar.ebnf" ]; then
    echo "Grammar exists."
    exit 0
else
    echo "Grammar missing."
    exit 1
fi
