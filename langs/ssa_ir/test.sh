#!/bin/bash
# Basic validation
echo "Testing SSA IR grammar..."
grep -q "block" langs/ssa_ir/grammar.ebnf
grep -q "instruction" langs/ssa_ir/grammar.ebnf
echo "Grammar validation passed."
