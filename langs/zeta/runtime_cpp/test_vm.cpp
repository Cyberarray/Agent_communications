#include "ssa_vm.hpp"
#include <cassert>

int main() {
    zeta::VM vm;
    std::vector<zeta::Instruction> program = {
        {zeta::OpCode::LOAD, 10, 0, 1},
        {zeta::OpCode::LOAD, 20, 0, 2},
        {zeta::OpCode::ADD, 1, 2, 3},
        {zeta::OpCode::HALT, 0, 0, 0}
    };
    vm.execute(program);
    return 0;
}
