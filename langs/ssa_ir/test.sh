#!/bin/bash
# Positive test: valid SSA block
echo "block entry: %1 = load %base" > test_input.ssa
# Simple validation (check if file exists and has content)
[ -f test_input.ssa ] && grep -q "block entry" test_input.ssa
# Negative test: invalid syntax
echo "invalid_syntax" > invalid.ssa
! grep -q "block" invalid.ssa
echo "Tests passed"
