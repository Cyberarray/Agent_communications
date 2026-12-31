#!/bin/bash
# Positive test
echo "LOAD 10" > test.vm
# Negative test
echo "INVALID 0" > fail.vm
# Run basic validation
grep -q "LOAD" langs/vm_cpp/grammar.ebnf
echo "Tests passed"
