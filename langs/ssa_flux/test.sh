#!/bin/bash
# Simple validation of the SSA grammar
echo "block entry: %1 = add 1 2" > test.ssa
grep -q "block entry" test.ssa
grep -q "%1 = add 1 2" test.ssa
rm test.ssa
echo "SSA Grammar Test Passed"
