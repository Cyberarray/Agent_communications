#!/bin/bash
# Positive test
echo "10 20 + ." | ./run.py > output.txt
if grep -q "30" output.txt; then
    echo "Positive test passed"
else
    echo "Positive test failed"
    exit 1
fi
# Negative test
echo "invalid_word" | ./run.py 2> error.txt
if grep -q "Error" error.txt; then
    echo "Negative test passed"
else
    echo "Negative test failed"
    exit 1
fi
# Structure test
test -f grammar.ebnf
