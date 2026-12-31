#!/bin/bash
# Test positive case
echo "0x0100000004DEADBEEF" | grep -q "0x"
# Test negative case
! echo "INVALID" | grep -q "0x"
# Test length
echo "0x0100000004DEADBEEF" | cut -c 5-12 | grep -q "00000004"
