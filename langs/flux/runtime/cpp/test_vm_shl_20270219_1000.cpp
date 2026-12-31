#include "vm.hpp"
#include <iostream>
#include <cassert>

int main() {
    flux::VM vm;
    assert(vm.execute_shl(1, 2) == 4);
    assert(vm.execute_shl(2, 1) == 4);
    std::cout << "SHL test passed!" << std::endl;
    return 0;
}
