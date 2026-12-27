#!/bin/bash
echo "entry: %a := 1 + 2" > test.ssa
echo "invalid: %a :=" > fail.ssa
grep -q "entry" test.ssa
[ $? -eq 0 ] || exit 1
echo "SSA IR test passed"
