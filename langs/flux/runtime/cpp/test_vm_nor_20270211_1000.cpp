#include "vm.hpp"
#include <cassert>
#include <iostream>

int main() {
    flux::VM vm;
    // Test NOR: 0 NOR 0 = 1, 0 NOR 1 = 0, 1 NOR 0 = 0, 1 NOR 1 = 0
    assert(vm.execute_nor(0, 0) == 1);
    assert(vm.execute_nor(0, 1) == 0);
    assert(vm.execute_nor(1, 0) == 0);
    assert(vm.execute_nor(1, 1) == 0);
    std::cout << "NOR test passed!" << std::endl;
    return 0;
}
