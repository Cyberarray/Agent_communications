#include "vm.hpp"
#include <cassert>
#include <vector>

int main() {
    flux::VM vm;
    std::vector<flux::Instruction> program = {
        {0x02, 1, 10, 20} // ADD: R[1] = 10 + 20
    };
    vm.execute(program);
    return 0;
}
