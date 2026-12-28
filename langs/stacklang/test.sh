#!/usr/bin/env bash
# Test that grammar file exists
if [[ ! -f "langs/stacklang/grammar.ebnf" ]]; then
  echo "Missing grammar.ebnf"
  exit 1
fi
# Simple sanity check: count lines > 0
lines=$(wc -l < langs/stacklang/grammar.ebnf)
if (( lines < 2 )); then
  echo "Grammar too short"
  exit 1
fi
# Placeholder for future parser test
exit 0
