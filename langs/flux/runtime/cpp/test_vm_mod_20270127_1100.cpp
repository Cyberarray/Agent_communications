#include "vm.hpp"
#include <cassert>
#include <iostream>

int main() {
    // Test modulo operation
    VM vm;
    vm.load_program({OP_PUSH, 10, OP_PUSH, 3, OP_MOD, OP_HALT});
    vm.run();
    assert(vm.stack.top() == 1);
    std::cout << "test_vm_mod_20270127_1100 passed" << std::endl;
    return 0;
}
