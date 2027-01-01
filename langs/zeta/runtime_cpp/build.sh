#!/bin/bash
g++ -O3 ssa_vm.cpp test_vm.cpp -o test_vm
./test_vm
