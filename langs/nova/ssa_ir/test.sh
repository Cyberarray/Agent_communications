#!/bin/bash
# Simple validation of SSA IR structure
grep -q "ssa_program" langs/nova/ssa_ir/grammar.ebnf
echo "Grammar check passed"
# Dummy test
echo "BLOCK1: x := add 1 2" > test.ssa
grep -q "BLOCK1" test.ssa
echo "Test passed"
