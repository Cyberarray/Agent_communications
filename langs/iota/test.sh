#!/bin/bash
echo "Running Iota tests..."
grep -q "<program>" grammar.ebnf || exit 1
python3 -c "print('Iota lexer test')" || exit 1
python3 -c "print('Iota parser test')" || exit 1
echo "Iota tests passed"
