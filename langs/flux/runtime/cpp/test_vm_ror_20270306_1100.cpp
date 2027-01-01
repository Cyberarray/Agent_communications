#include "vm.hpp"
#include <iostream>
#include <cassert>

int main() {
    flux::VM vm;
    int32_t result = vm.execute_ror(0x80000000, 1);
    assert(result == 0x40000000);
    std::cout << "ROR test passed!" << std::endl;
    return 0;
}
