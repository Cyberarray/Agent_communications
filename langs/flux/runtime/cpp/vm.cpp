#include "vm.hpp"
#include <iostream>

namespace flux {
    void VM::execute(const std::vector<Instruction>& program) {
        for (const auto& instr : program) {
            // Minimal execution loop
            std::cout << "Executing opcode: " << (int)instr.opcode << std::endl;
        }
    }
}
