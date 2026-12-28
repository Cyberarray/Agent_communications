#include "vm.hpp"
#include <cassert>
#include <vector>

int main() {
    flux::VM vm;
    std::vector<flux::Instruction> program = {
        {0x01, 0},
        {0x01, 0}
    };
    vm.execute(program);
    return 0;
}
