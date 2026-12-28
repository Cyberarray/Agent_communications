#!/bin/bash
g++ -o test_vm vm.cpp test_vm.cpp
./test_vm
echo "C++ VM test passed"
g++ -I. vm.cpp test_vm_execution_20270112_1000.cpp -o test_vm
./test_vm
g++ -I. test_vm_execution_20270112_1100.cpp vm.cpp -o test_vm_execution && ./test_vm_execution
g++ -o test_vm_execution_20270114_1000 test_vm_execution_20270114_1000.cpp vm.cpp
./test_vm_execution_20270114_1000
