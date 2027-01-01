#include "ssa_vm.hpp"
#include <iostream>
#include <vector>

namespace zeta {
    void VM::execute(const std::vector<Instruction>& program) {
        std::vector<int32_t> registers(1024, 0);
        for (const auto& instr : program) {
            switch (instr.op) {
                case OpCode::ADD:
                    registers[instr.dest] = registers[instr.arg1] + registers[instr.arg2];
                    break;
                case OpCode::SUB:
                    registers[instr.dest] = registers[instr.arg1] - registers[instr.arg2];
                    break;
                case OpCode::LOAD:
                    registers[instr.dest] = instr.arg1;
                    break;
                case OpCode::HALT:
                    return;
                default:
                    break;
            }
        }
    }
}
