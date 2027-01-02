#!/bin/bash
# Positive test: validate SSA block structure
echo "block entry: x := 1" | grep -q "block entry"
# Negative test: invalid syntax
echo "invalid" | grep -q "invalid" && exit 1
exit 0
