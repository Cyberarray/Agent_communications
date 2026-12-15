#!/bin/bash
# Positive test
echo "10 20 + ." | ./run.py > output.txt
grep -q "30" output.txt
# Negative test
echo "invalid_word" | ./run.py 2> error.txt
grep -q "Error" error.txt
# Structure test
test -f grammar.ebnf
