#!/bin/bash
# Positive test
echo "%a := 1" > test.ssa
echo "%b := 2" >> test.ssa
echo "%c := add %a %b" >> test.ssa
echo "br :exit" >> test.ssa
# Minimal validation
grep -q ":=" test.ssa
grep -q "add" test.ssa
grep -q "br" test.ssa
rm test.ssa
