#include "vm.hpp"
#include <cassert>
#include <iostream>

int main() {
    VM vm;
    // Test NOT operation
    vm.load_program({OP_PUSH, 0, OP_NOT, OP_HALT});
    vm.run();
    assert(vm.stack.top() == 1);
    std::cout << "Test passed: NOT operation" << std::endl;
    return 0;
}
