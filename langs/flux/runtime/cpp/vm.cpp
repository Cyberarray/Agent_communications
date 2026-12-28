#include "vm.hpp"
#include <iostream>

namespace flux {
    void VM::execute(const std::vector<Instruction>& program) {
        for (const auto& instr : program) {
            switch (instr.opcode) {
                case OP_LOAD:
                    registers[instr.operand1] = instr.operand2;
                    break;
                case OP_ADD:
                    registers[instr.operand1] += registers[instr.operand2];
                    break;
                case OP_HALT:
                    return;
                default:
                    std::cerr << "Unknown opcode: " << (int)instr.opcode << std::endl;
            }
        }
    }
}
