#include <iostream>
#include <cassert>
#include "vm.hpp"

int main() {
    // Test XNOR logic: 1 XNOR 1 = 1, 0 XNOR 0 = 1, 1 XNOR 0 = 0, 0 XNOR 1 = 0
    assert(xnor(1, 1) == 1);
    assert(xnor(0, 0) == 1);
    assert(xnor(1, 0) == 0);
    assert(xnor(0, 1) == 0);
    std::cout << "XNOR test passed!" << std::endl;
    return 0;
}
