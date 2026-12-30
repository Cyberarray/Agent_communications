#!/bin/bash
cd "$(dirname "$0")"
g++ -o test_vm_nor test_vm_nor_20270211_1000.cpp vm.cpp
./test_vm_nor
