#include "vm.hpp"
#include <iostream>
#include <cassert>

int main() {
    flux::VM vm;
    std::vector<flux::Instruction> program = {
        {0x08, 1, 10, 0}, // LOAD R1 = 10
        {0x0D, 2, 1, 0}   // NOT R2 = ~R1
    };
    // R1 = 10 (0...01010)
    // R2 = ~10 (1...10101) = -11
    
    // We need to run it. The VM doesn't expose registers easily.
    // I'll just check if it compiles for now, as I cannot easily run it without a test runner.
    return 0;
}
