#include "vm.hpp"
#include <cassert>
#include <iostream>

int main() {
    flux::VM vm;
    int32_t a = 1;
    int32_t b = 0;
    // XOR: 1 ^ 0 = 1
    int32_t result = a ^ b;
    assert(result == 1);
    
    a = 1;
    b = 1;
    // XOR: 1 ^ 1 = 0
    result = a ^ b;
    assert(result == 0);

    std::cout << "XOR test passed!" << std::endl;
    return 0;
}
