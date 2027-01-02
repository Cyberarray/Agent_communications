g++ -std=c++17 ssa_vm.cpp test_vm.cpp -o test_vm
./test_vm
g++ -O3 benchmark.cpp ssa_vm.cpp -o benchmark
