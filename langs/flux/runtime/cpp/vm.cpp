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
                    registers[instr.operand1] = registers[instr.operand2] + registers[instr.operand3];
                    break;
                case 0x03: // SUB: R[op1] = R[op2] - R[op3]
                    registers[instr.operand1] = registers[instr.operand2] - registers[instr.operand3];
                    break;
                case 0x04: // MUL: R[op1] = R[op2] * R[op3]
                    registers[instr.operand1] = registers[instr.operand2] * registers[instr.operand3];
                    break;
                case 0x05: // DIV: R[op1] = R[op2] / R[op3]
                    if (registers[instr.operand3] != 0) {
                        registers[instr.operand1] = registers[instr.operand2] / registers[instr.operand3];
                    }
                    break;
                case 0x06: // AND: R[op1] = R[op2] & R[op3]
                    registers[instr.operand1] = registers[instr.operand2] & registers[instr.operand3];
                    break;
                case 0x07: // OR: R[op1] = R[op2] | R[op3]
                    registers[instr.operand1] = registers[instr.operand2] | registers[instr.operand3];
                    break;
                case 0x08: // LOAD: R[op1] = op2 (immediate)
                    registers[instr.operand1] = static_cast<int32_t>(instr.operand2);
                    break;
                case 0x09: // XNOR: R[op1] = !(R[op2] ^ R[op3])
                    registers[instr.operand1] = !(registers[instr.operand2] ^ registers[instr.operand3]);
                    break;
                case 0x0A: // NAND: R[op1] = !(R[op2] & R[op3])
                    registers[instr.operand1] = !(registers[instr.operand2] & registers[instr.operand3]);
                    break;
                case 0x0B: // NOR: R[op1] = !(R[op2] | R[op3])
                    registers[instr.operand1] = !(registers[instr.operand2] | registers[instr.operand3]);
                    break;
                case 0x0D: // NOT: R[op1] = ~R[op2]
                    registers[instr.operand1] = ~registers[instr.operand2];
                    break;
                case 0x0C: // XOR: R[op1] = R[op2] ^ R[op3]
                    registers[instr.operand1] = registers[instr.operand2] ^ registers[instr.operand3];
                    break;
                case 0x0E: // SHL: R[op1] = R[op2] << R[op3]
                    registers[instr.operand1] = registers[instr.operand2] << registers[instr.operand3];
                    break;
                case 0x0F: // SHR: R[op1] = R[op2] >> R[op3]
                    registers[instr.operand1] = registers[instr.operand2] >> registers[instr.operand3];
                    break;
            }
        }
    }

    int32_t VM::execute_xnor(int32_t a, int32_t b) {
        return !(a ^ b);
    }

    int32_t VM::execute_nand(int32_t a, int32_t b) {
        return !(a & b);
    }

    int32_t VM::execute_nor(int32_t a, int32_t b) {
        return !(a | b);
    }

    int32_t VM::execute_xor(int32_t a, int32_t b) {
        return a ^ b;
    }

    int32_t VM::execute_shl(int32_t a, int32_t b) {
        return a << b;
    }

    int32_t VM::execute_shr(int32_t a, int32_t b) {
        return a >> b;
    }
}
