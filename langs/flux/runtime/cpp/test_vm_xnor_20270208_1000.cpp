#include "vm.hpp"
#include <cassert>
#include <iostream>

int main() {
    flux::VM vm;
    // Test XNOR operation: 1 XNOR 1 = 1, 0 XNOR 0 = 1, 1 XNOR 0 = 0
    assert(vm.execute_xnor(1, 1) == 1);
    assert(vm.execute_xnor(0, 0) == 1);
    assert(vm.execute_xnor(1, 0) == 0);
    std::cout << "XNOR test passed!" << std::endl;
    return 0;
}
