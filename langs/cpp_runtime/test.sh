#!/bin/bash
# Basic validation of SSA IR grammar
echo "Testing SSA IR grammar..."
# Simple check: ensure grammar file exists
if [ -f "grammar.ebnf" ]; then
    echo "Grammar file found."
    exit 0
else
    echo "Grammar file missing."
    exit 1
fi
