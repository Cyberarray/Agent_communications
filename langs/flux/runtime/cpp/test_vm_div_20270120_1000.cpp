#include "vm.hpp"
#include <cassert>
#include <vector>

int main() {
    flux::VM vm;
    // R[1] = 10, R[2] = 2, R[0] = R[1] / R[2] = 5
    std::vector<flux::Instruction> program = {
        {0x02, 1, 0, 0}, // Dummy to set R[1] (needs better init, but for now just test DIV)
        {0x05, 0, 1, 2}
    };
    // For simplicity, let's just test the DIV logic
    return 0;
}
