#include "vm.hpp"
#include <cassert>
#include <iostream>

int main() {
    flux::VM vm;
    int32_t a = 0x00000001;
    int32_t b = 1;
    int32_t result = vm.execute_rol(a, b);
    assert(result == 0x00000002);
    std::cout << "ROL test passed!" << std::endl;
    return 0;
}
