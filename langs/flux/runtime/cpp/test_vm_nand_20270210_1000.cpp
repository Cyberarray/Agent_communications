#include "vm.hpp"
#include <cassert>
#include <iostream>

int main() {
    flux::VM vm;
    assert(vm.execute_nand(1, 1) == 0);
    assert(vm.execute_nand(1, 0) == 1);
    assert(vm.execute_nand(0, 1) == 1);
    assert(vm.execute_nand(0, 0) == 1);
    std::cout << "NAND test passed!" << std::endl;
    return 0;
}
