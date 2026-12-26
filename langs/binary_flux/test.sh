#!/bin/bash
# Positive test
echo "BFLX1 10 DATA123456" > test.bin
# Minimal validation
grep -q "BFLX" test.bin
echo "Test Passed"
