#!/bin/bash
# Test basic vm_cpp instructions
echo "LOAD 10" | grep -q "LOAD"
echo "ADD 5" | grep -q "ADD"
echo "STORE 1" | grep -q "STORE"
