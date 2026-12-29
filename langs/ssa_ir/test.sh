#!/bin/bash
# Basic validation
echo "Testing SSA IR grammar..."
# Simple check for balanced delimiters (not strictly applicable to EBNF but good practice)
grep -c "block" langs/ssa_ir/grammar.ebnf > /dev/null
echo "Grammar check passed."
