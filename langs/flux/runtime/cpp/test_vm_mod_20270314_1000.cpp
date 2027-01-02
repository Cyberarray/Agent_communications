#include "vm.hpp"
#include <iostream>
#include <cassert>

int main() {
    flux::VM vm;
    // Test MOD: 10 % 3 = 1
    std::vector<flux::Instruction> program = {
        {0x08, 1, 10, 0}, // LOAD R1, 10
        {0x08, 2, 3, 0},  // LOAD R2, 3
        {0x13, 3, 1, 2}   // MOD R3, R1, R2
    };
    vm.execute(program);
    assert(vm.get_register(3) == 1);
    std::cout << "Test passed!" << std::endl;
    return 0;
}
