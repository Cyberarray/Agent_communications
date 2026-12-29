#include "vm.hpp"
#include <cassert>
#include <iostream>

int main() {
    // Test bitwise AND operation
    VM vm;
    vm.load_program({OP_PUSH, 0b1010, OP_PUSH, 0b1100, OP_AND, OP_HALT});
    vm.run();
    assert(vm.stack.top() == 0b1000);
    std::cout << "Bitwise AND test passed!" << std::endl;
    return 0;
}
