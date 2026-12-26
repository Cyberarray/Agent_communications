#!/bin/bash
# Simple validation of SSA IR structure
grep -q "ssa_program" langs/flux/ssa_ir.ebnf
if [ $? -eq 0 ]; then
    echo "SSA IR grammar validated."
else
    echo "SSA IR grammar validation failed."
    exit 1
fi
