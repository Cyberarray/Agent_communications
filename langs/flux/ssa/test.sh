#!/bin/bash
# Basic validation of SSA IR structure
grep -q "block" langs/flux/ssa/grammar.ebnf
if [ $? -eq 0 ]; then
    echo "SSA Grammar check passed"
else
    echo "SSA Grammar check failed"
    exit 1
fi
