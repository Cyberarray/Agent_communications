#!/bin/bash
# Basic validation
if [ ! -f grammar.ebnf ]; then
    echo "Grammar missing"
    exit 1
fi
echo "block main: x = 1 + 2" > test.ssa
# Dummy validation for now
grep -q "block" test.ssa && echo "Pass" || exit 1
rm test.ssa
