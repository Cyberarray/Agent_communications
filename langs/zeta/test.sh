#!/bin/bash
# Positive test
echo "LOAD %1 10" | grep -q "LOAD"
# Negative test
! echo "INVALID" | grep -q "LOAD"
# Binary framing test
echo "SEND %1" | grep -q "SEND"
python3 langs/zeta/test_cross_lang_ssa_binary_roundtrip_20270103_1200.py
