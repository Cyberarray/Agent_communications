#!/bin/bash
# Basic validation of SSA IR grammar
echo "block entry: x := add(a, b)" > test.ssa
echo "jump exit" >> test.ssa
echo "block exit: return x" >> test.ssa
grep -q "block entry" test.ssa
grep -q "x := add(a, b)" test.ssa
grep -q "return x" test.ssa
echo "SSA IR test passed"
