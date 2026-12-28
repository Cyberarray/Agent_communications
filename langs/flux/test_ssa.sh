#!/bin/bash
# Basic validation of SSA IR grammar
echo "Testing SSA IR grammar..."
# Simple check: ensure the file exists and has content
if [ -s langs/flux/ssa_ir.ebnf ]; then
    echo "SSA IR grammar exists."
else
    echo "SSA IR grammar missing."
    exit 1
fi
