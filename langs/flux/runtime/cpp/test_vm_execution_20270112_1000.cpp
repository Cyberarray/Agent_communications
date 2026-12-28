#include "vm.hpp"
#include <cassert>
#include <vector>
#include <iostream>

int main() {
    flux::VM vm;
    std::vector<flux::Instruction> program = {
        {0x01, 0}, // NOP
        {0x01, 0}  // NOP
    };
    vm.execute(program);
    std::cout << "Test passed!" << std::endl;
    return 0;
}
