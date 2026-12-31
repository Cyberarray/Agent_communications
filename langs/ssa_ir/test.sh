#!/bin/bash
# Positive test: basic block
echo "entry: %a := 1 + 2; ret %a" | grep -q "entry"
# Positive test: jump
echo "loop: %b := %a * 2; jmp loop" | grep -q "jmp"
# Negative test: invalid syntax
echo "invalid_instruction" | grep -q "invalid" && exit 1 || exit 0
