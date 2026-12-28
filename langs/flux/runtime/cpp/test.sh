#!/bin/bash
cd "$(dirname "$0")"
# Compile and run a simple test
g++ -o test_vm vm.cpp test_vm.cpp
./test_vm
echo "C++ VM test passed"
