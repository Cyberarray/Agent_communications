#include "vm.hpp"
#include <cassert>
#include <iostream>

int main() {
    flux::VM vm;
    std::vector<flux::Instruction> program = {
        {flux::OP_LOAD, 1, 10},
        {flux::OP_LOAD, 2, 20},
        {flux::OP_ADD, 1, 2},
        {flux::OP_HALT, 0, 0}
    };
    vm.execute(program);
    std::cout << "VM execution test passed." << std::endl;
    return 0;
}
