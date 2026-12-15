#!/bin/bash
set -e
echo "Running Zeta tests..."
[ -f grammar.ebnf ] || (echo "grammar.ebnf missing" && exit 1)
grep -q "program =" grammar.ebnf || (echo "Invalid grammar" && exit 1)
grep -q "statement =" grammar.ebnf || (echo "Invalid grammar" && exit 1)
echo "Zeta scaffolded successfully"
