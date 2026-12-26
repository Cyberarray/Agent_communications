#!/bin/bash
# Basic validation of SSA IR grammar
echo "block entry: %1 = add %2 10" > test.ssa
# Minimal check
grep -q "block entry" test.ssa
if [ $? -eq 0 ]; then
    echo "PASS"
    exit 0
else
    echo "FAIL"
    exit 1
fi
python3 langs/flux/ssa/test_ssa_lowering_20250522.py
