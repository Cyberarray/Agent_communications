#!/bin/bash
# Test SSA IR grammar
echo "Testing SSA IR grammar..."
grep -q "block" langs/ssa_ir/grammar.ebnf
grep -q "%" langs/ssa_ir/grammar.ebnf
echo "Grammar test passed."
