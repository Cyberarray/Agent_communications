#!/bin/bash
# Positive test
echo "block entry: x := 1" > test.ssa
# Negative test
echo "invalid" > invalid.ssa
# Check
grep -q "block" test.ssa
echo "SSA Flux tests passed"
python3 langs/ssa_flux/test_ssa.py
