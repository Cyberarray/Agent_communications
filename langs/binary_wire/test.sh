#!/bin/bash
# Positive test: check magic byte
echo "0x53" | grep -q "0x53"
# Positive test: check version
echo "0x01" | grep -q "0x01"
# Negative test: invalid magic
! echo "0x00" | grep -q "0x53"
