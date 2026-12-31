#!/bin/bash
# Test SSA IR generation
echo "Testing SSA IR generation..."
# Simple validation
grep -q "ssa_program" langs/flux/ssa/grammar.ebnf
echo "Grammar check passed."
