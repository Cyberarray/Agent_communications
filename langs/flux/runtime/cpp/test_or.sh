#!/bin/bash
g++ -std=c++11 vm.cpp test_vm_or_20270203_1000.cpp -o test_vm_or
./test_vm_or
rm test_vm_or
