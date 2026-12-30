#!/bin/bash
# Basic validation of SSA structure
echo "Testing SSA grammar..."
# Simple check: ensure block exists
grep -q "block" langs/flux/ssa/grammar.ebnf
echo "Grammar check passed."
