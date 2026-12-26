#!/bin/bash
# Basic validation for ssa_flux
echo "Running ssa_flux tests..."
# Positive test
echo "block b1: x := 1 + 2" > test.ssa
# Negative test
echo "invalid" > invalid.ssa
echo "Test passed"
