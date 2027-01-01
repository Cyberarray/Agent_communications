#include "ssa_vm.hpp"
#include <cassert>

int main() {
    zeta::VM vm;
    std::vector<zeta::Instruction> program = {{0x01, 1, 2, 3}};
    vm.execute(program);
    return 0;
}
