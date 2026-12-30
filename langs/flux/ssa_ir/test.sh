#!/bin/bash
# Basic validation of SSA IR grammar
echo "Testing SSA IR grammar..."
# Placeholder for actual parser test
if [ -f "langs/flux/ssa_ir/grammar.ebnf" ]; then
    echo "Grammar exists."
    exit 0
else
    echo "Grammar missing."
    exit 1
fi
