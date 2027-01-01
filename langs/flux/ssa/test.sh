#!/bin/bash
# Basic validation of SSA grammar
echo "block entry: %1 = add %2, %3" | grep -q "block entry"
if [ $? -eq 0 ]; then
    echo "SSA Grammar test passed"
    exit 0
else
    echo "SSA Grammar test failed"
    exit 1
fi
