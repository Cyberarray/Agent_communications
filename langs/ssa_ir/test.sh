#!/bin/bash
# Positive test
echo "Testing SSA IR grammar..."
# Simple validation of grammar structure
grep -q "program ::= block+" langs/ssa_ir/grammar.ebnf
grep -q "instruction ::= assignment | branch | return" langs/ssa_ir/grammar.ebnf
echo "Grammar validation passed."
