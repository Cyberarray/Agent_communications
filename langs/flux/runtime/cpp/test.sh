#!/bin/bash
cd "$(dirname "$0")"
# Compile and run a simple test
g++ -o test_vm vm.cpp test_vm.cpp
./test_vm
echo "C++ VM test passed"
g++ -I. vm.cpp test_vm_execution_20270117_1100.cpp -o test_vm_1100 && ./test_vm_1100
g++ -I. test_vm_execution_20270117_1200.cpp vm.cpp -o test_vm_execution_20270117_1200 && ./test_vm_execution_20270117_1200
g++ -I. vm.cpp test_vm_div_20270120_1000.cpp -o test_vm_div
./test_vm_div
g++ -o test_vm_binary_20270121_1000 test_vm_binary_20270121_1000.cpp && ./test_vm_binary_20270121_1000
g++ -I. vm.cpp test_vm_new_op_20270125_1000.cpp -o test_vm_new_op && ./test_vm_new_op
g++ -I. test_vm_bitwise_20270126_1000.cpp vm.cpp -o test_vm_bitwise_20270126_1000 && ./test_vm_bitwise_20270126_1000
g++ -I. test_vm_mod_20270127_1100.cpp vm.cpp -o test_vm_mod && ./test_vm_mod
g++ -I. test_vm_not_20270129_1000.cpp vm.cpp -o test_vm_not_20270129_1000 && ./test_vm_not_20270129_1000
g++ -o test_vm_or_20270130_1000 test_vm_or_20270130_1000.cpp vm.cpp && ./test_vm_or_20270130_1000
g++ -o test_vm_and_20270131_1000 test_vm_and_20270131_1000.cpp vm.cpp && ./test_vm_and_20270131_1000
g++ -o test_vm_bitwise_and_20270201_1000 test_vm_bitwise_and_20270201_1000.cpp vm.cpp && ./test_vm_bitwise_and_20270201_1000
g++ -o test_vm_nand_20270202_1000 test_vm_nand_20270202_1000.cpp vm.cpp && ./test_vm_nand_20270202_1000
g++ -I. test_vm_nor_20270207_1000.cpp vm.cpp -o test_vm_nor_20270207_1000 && ./test_vm_nor_20270207_1000
g++ -I. test_vm_xnor_20270208_1000.cpp vm.cpp -o test_vm_xnor_20270208_1000 && ./test_vm_xnor_20270208_1000
g++ -o test_vm_xnor_20270209_1000 test_vm_xnor_20270209_1000.cpp vm.cpp && ./test_vm_xnor_20270209_1000
g++ -std=c++17 vm.cpp test_vm_nand_20270210_1000.cpp -o test_vm_nand && ./test_vm_nand
g++ -I. test_vm_xor_20270212_1000.cpp vm.cpp -o test_vm_xor && ./test_vm_xor
g++ -o test_vm_logic_refinement_20270215_1000 test_vm_logic_refinement_20270215_1000.cpp vm.cpp && ./test_vm_logic_refinement_20270215_1000
g++ -I. vm.cpp test_vm_shl_20270219_1000.cpp -o test_vm_shl && ./test_vm_shl
g++ -I. vm.cpp test_vm_ror_20270306_1100.cpp -o test_vm_ror && ./test_vm_ror
