#include <iostream>
#include <cassert>
#include "vm.hpp"

int main() {
    // Basic test for the C++ VM runtime
    FluxVM vm;
    assert(vm.init() == 0);
    std::cout << "VM initialized successfully." << std::endl;
    return 0;
}
