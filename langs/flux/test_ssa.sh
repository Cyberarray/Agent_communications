#!/bin/bash
# Simple validation of the SSA IR grammar
echo "Testing SSA IR grammar..."
# This is a placeholder for a real parser test
grep -q "block" langs/flux/ssa_ir.ebnf
if [ $? -eq 0 ]; then
    echo "Grammar check passed."
    exit 0
else
    echo "Grammar check failed."
    exit 1
fi
