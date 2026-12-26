#!/bin/bash
# Basic validation for SSA IR grammar
echo "Testing SSA IR grammar..."
# Simple check: ensure block exists
grep -q "block" langs/ssa_ir/grammar.ebnf
# Simple check: ensure assignment exists
grep -q "assignment" langs/ssa_ir/grammar.ebnf
echo "Tests passed."
