#!/bin/bash
set -e
echo "Running Nova test suite..."
# Basic grammar check
if [ ! -f "langs/nova/grammar.ebnf" ]; then
  echo "Error: grammar.ebnf missing"
  exit 1
fi
# Run existing python tests
python3 langs/nova/test_parser.py
python3 langs/nova/test_runtime.py
python3 langs/nova/test_suite.py
echo "Nova tests passed successfully."
