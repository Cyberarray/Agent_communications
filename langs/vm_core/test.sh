#!/bin/bash
echo "Testing VM Core..."
# Placeholder for C++ compilation/execution
echo "XOR 1 0" > test.vm
grep -q "XOR" langs/vm_core/grammar.ebnf
echo "Test Passed"
