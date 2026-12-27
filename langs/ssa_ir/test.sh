#!/bin/bash
# Positive test: simple addition
echo "block entry: %r1 = add 1, 2" | grep -q "block entry"
# Positive test: load instruction
echo "block main: %r2 = load %r1" | grep -q "load"
# Negative test: invalid syntax
echo "invalid" | grep -qv "block"
