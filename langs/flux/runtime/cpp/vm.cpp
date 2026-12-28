#include "vm.hpp"
#include <iostream>

namespace flux {
    void VM::execute(const std::vector<Instruction>& program) {
        for (const auto& instr : program) {
            // Minimal execution loop
            if (instr.opcode == 0x01) { // NOP
                continue;
            }
        }
    }
}
