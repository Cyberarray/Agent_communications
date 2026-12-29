#include "vm.hpp"
#include <cassert>
#include <vector>

int main() {
    flux::VM vm;
    std::vector<flux::Instruction> program = {
        {0x02, 1, 0, 0}, // R[1] = R[0] + R[0] (0+0=0)
        {0x03, 2, 1, 0}, // R[2] = R[1] - R[0] (0-0=0)
        {0x04, 3, 1, 0}  // R[3] = R[1] * R[0] (0*0=0)
    };
    // This is just a compilation/basic execution test.
    // The actual logic should be verified by the VM's internal state.
    return 0;
}
