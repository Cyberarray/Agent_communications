#!/bin/bash
# Positive test
echo "x := 1 + 2" | ./parse_ssa_ir.py || exit 1
# Negative test
echo "invalid syntax" | ./parse_ssa_ir.py && exit 1
# Basic check
echo "ret 0" | ./parse_ssa_ir.py || exit 1
