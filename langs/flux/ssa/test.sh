#!/bin/bash
# Basic validation of SSA IR grammar
echo "Testing SSA IR grammar..."
# Simple check: ensure the file exists and has content
if [ -s langs/flux/ssa/grammar.ebnf ]; then
    echo "Grammar file exists and is not empty."
    exit 0
else
    echo "Grammar file missing or empty."
    exit 1
fi
