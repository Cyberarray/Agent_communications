#include "vm.hpp"
#include <iostream>
#include <vector>

namespace flux {
    void VM::execute(const std::vector<Instruction>& program) {
        std::vector<int32_t> registers(256, 0);
        for (const auto& instr : program) {
            switch (instr.opcode) {
                case 0x01: // NOP
                    break;
                case 0x02: // ADD: R[op1] = R[op2] + R[op3]
                    // Simplified for demonstration: R[op1] = op2 + op3
                    registers[instr.operand1] = instr.operand2 + instr.operand3;
                    break;
            }
        }
    }
}
