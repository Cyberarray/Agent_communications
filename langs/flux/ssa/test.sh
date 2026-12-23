#!/bin/bash
# Basic validation of SSA grammar
echo "Validating SSA grammar..."
# Placeholder for actual parser validation
if [ -f "langs/flux/ssa/grammar.ebnf" ]; then
    echo "Grammar exists."
    exit 0
else
    echo "Grammar missing."
    exit 1
fi
