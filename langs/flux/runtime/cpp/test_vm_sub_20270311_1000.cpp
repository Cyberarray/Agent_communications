#include <iostream>
#include <cassert>
#include "vm.hpp"

int main() {
    VM vm;
    // Assuming SUB opcode is 0x04
    vm.load_program({0x04, 10, 5}); 
    vm.run();
    assert(vm.get_register(0) == 5);
    std::cout << "SUB test passed" << std::endl;
    return 0;
}
