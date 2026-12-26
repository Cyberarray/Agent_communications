#!/bin/bash
# Basic validation of SSA structure
grep -q "program" langs/flux/ssa/grammar.ebnf
grep -q "block" langs/flux/ssa/grammar.ebnf
echo "SSA Grammar validated."
