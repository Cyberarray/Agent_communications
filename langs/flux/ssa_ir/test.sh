#!/bin/bash
# Test SSA IR grammar
echo "Testing SSA IR grammar..."
# Simple validation check
if [ -f langs/flux/ssa_ir/grammar.ebnf ]; then
    echo "Grammar file exists."
    exit 0
else
    echo "Grammar file missing."
    exit 1
fi
