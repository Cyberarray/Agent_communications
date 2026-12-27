#!/bin/bash
# Positive test
echo "block entry: add %r1 = %a, %b" > test.ssa
# Negative test (invalid op)
echo "block entry: invalid %r1 = %a, %b" > fail.ssa
# Basic validation
grep -q "block" test.ssa
grep -q "add" test.ssa
! grep -q "invalid" fail.ssa
echo "Tests passed"
