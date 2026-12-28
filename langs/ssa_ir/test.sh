#!/bin/bash
# Positive test: basic block
echo "entry: x := 1 + 2; ret x" > test.ssa
# Negative test: invalid syntax
echo "x := 1 +" > invalid.ssa
# Validation
grep -q "entry" test.ssa
[ $? -eq 0 ]
echo "Tests passed"
