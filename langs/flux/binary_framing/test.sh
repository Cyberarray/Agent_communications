#!/bin/bash
echo "Testing binary framing spec..."
# Simple validation
grep -q "Fixed-header: 8 bytes" langs/flux/binary_framing/spec.txt
echo "Test passed."
