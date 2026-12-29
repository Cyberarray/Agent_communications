#include "vm.hpp"
#include <cassert>
#include <vector>

int main() {
    flux::VM vm;
    std::vector<flux::Instruction> program = {
        {0x02, 1, 2, 3}, // R[1] = R[2] + R[3]
        {0x03, 4, 1, 2}, // R[4] = R[1] - R[2]
        {0x04, 5, 4, 3}  // R[5] = R[4] * R[3]
    };
    // This is a compilation/linkage test for the new opcodes
    return 0;
}
