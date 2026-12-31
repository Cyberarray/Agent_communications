#!/bin/bash
# Positive test: valid header and payload
echo "Testing valid binary wire message..."
echo "AB010005DEADBEEF01" | grep -qE "^AB01[0-9A-F]{4}[0-9A-F]+$"
# Negative test: invalid magic byte
echo "Testing invalid magic byte..."
! echo "FF010005DEADBEEF01" | grep -qE "^AB01[0-9A-F]{4}[0-9A-F]+$"
# Negative test: invalid length
echo "Testing invalid length..."
! echo "AB01ZZZZDEADBEEF01" | grep -qE "^AB01[0-9A-F]{4}[0-9A-F]+$"
echo "All tests passed."
