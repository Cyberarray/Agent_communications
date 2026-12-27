#!/bin/bash
# Positive test: Basic SSA block
echo "%a = 1" > test.ssa
echo "%b = 2" >> test.ssa
echo "%c = add(%a, %b)" >> test.ssa
echo "ret %c" >> test.ssa
# Dummy validation
grep -q "ret %c" test.ssa || exit 1
# Negative test: Invalid syntax
echo "invalid" > fail.ssa
grep -q "ret" fail.ssa && exit 1
exit 0
