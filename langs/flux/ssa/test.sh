#!/bin/bash
# Basic validation of SSA IR grammar and lowering
echo "Testing SSA IR grammar..."
if [ -s langs/flux/ssa/grammar.ebnf ]; then
    echo "Grammar file exists."
else
    echo "Grammar file missing."
    exit 1
fi

echo "Testing SSA IR lowering..."
python3 langs/flux/ssa/test_ssa_lowering.py
if [ $? -eq 0 ]; then
    echo "SSA lowering test passed."
    exit 0
else
    echo "SSA lowering test failed."
    exit 1
fi
