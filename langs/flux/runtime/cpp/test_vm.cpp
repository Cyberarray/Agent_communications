#include "vm.hpp"
#include <cassert>

int main() {
    flux::VM vm;
    std::vector<flux::Instruction> program = {{0x01, 100}};
    vm.execute(program);
    return 0;
}
