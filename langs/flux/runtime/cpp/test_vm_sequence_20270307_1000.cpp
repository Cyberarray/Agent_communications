#include "vm.hpp"
#include <iostream>
#include <cassert>
#include <vector>

int main() {
    flux::VM vm;
    std::vector<flux::Instruction> program = {
        {0x08, 1, 10, 0}, // LOAD R1, 10
        {0x08, 2, 5, 0},  // LOAD R2, 5
        {0x02, 3, 1, 2}   // ADD R3, R1, R2
    };
    vm.execute(program);
    assert(vm.get_register(3) == 15);
    std::cout << "Sequence test passed!" << std::endl;
    return 0;
}
