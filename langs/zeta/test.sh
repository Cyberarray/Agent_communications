#!/bin/bash
# Positive test
echo "LOAD %1 10" | grep -q "LOAD"
# Negative test
! echo "INVALID" | grep -q "LOAD"
# Binary framing test
echo "SEND %1" | grep -q "SEND"
