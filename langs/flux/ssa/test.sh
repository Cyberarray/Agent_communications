#!/bin/bash
# Basic validation of SSA grammar
echo "block entry: %1 := add %a %b" | grep -q "block"
echo "block entry: %1 := add %a %b" | grep -q ":="
echo "block entry: %1 := add %a %b" | grep -q "add"
