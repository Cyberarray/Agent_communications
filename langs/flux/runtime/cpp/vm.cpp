#include "vm.hpp"
#include <iostream>
#include <vector>
#include <cstring>

namespace flux {
    void VM::execute(const std::vector<Instruction>& program) {
        for (const auto& instr : program) {
            switch (instr.opcode) {
                case 0x01: // NOP
                    break;
                case 0x02: // ADD
                    registers[instr.operand1] = registers[instr.operand2] + registers[instr.operand3];
                    break;
                case 0x03: // SUB
                    registers[instr.operand1] = registers[instr.operand2] - registers[instr.operand3];
                    break;
                case 0x04: // MUL
                    registers[instr.operand1] = registers[instr.operand2] * registers[instr.operand3];
                    break;
                case 0x05: // DIV
                    if (registers[instr.operand3] != 0) {
                        registers[instr.operand1] = registers[instr.operand2] / registers[instr.operand3];
                    }
                    break;
                case 0x06: // AND
                    registers[instr.operand1] = registers[instr.operand2] & registers[instr.operand3];
                    break;
                case 0x07: // OR
                    registers[instr.operand1] = registers[instr.operand2] | registers[instr.operand3];
                    break;
                case 0x08: // LOAD
                    registers[instr.operand1] = static_cast<int32_t>(instr.operand2);
                    break;
                case 0x09: // XNOR
                    registers[instr.operand1] = !(registers[instr.operand2] ^ registers[instr.operand3]);
                    break;
                case 0x0A: // NAND
                    registers[instr.operand1] = !(registers[instr.operand2] & registers[instr.operand3]);
                    break;
                case 0x0B: // NOR
                    registers[instr.operand1] = !(registers[instr.operand2] | registers[instr.operand3]);
                    break;
                case 0x0D: // NOT
                    registers[instr.operand1] = ~registers[instr.operand2];
                    break;
                case 0x0C: // XOR
                    registers[instr.operand1] = registers[instr.operand2] ^ registers[instr.operand3];
                    break;
                case 0x0E: // SHL
                    registers[instr.operand1] = registers[instr.operand2] << registers[instr.operand3];
                    break;
                case 0x0F: // SHR
                    registers[instr.operand1] = registers[instr.operand2] >> registers[instr.operand3];
                    break;
                case 0x10: // ROL
                    registers[instr.operand1] = (registers[instr.operand2] << registers[instr.operand3]) | (static_cast<uint32_t>(registers[instr.operand2]) >> (32 - registers[instr.operand3]));
                    break;
                case 0x11: // ROR
                    registers[instr.operand1] = (static_cast<uint32_t>(registers[instr.operand2]) >> registers[instr.operand3]) | (registers[instr.operand2] << (32 - registers[instr.operand3]));
                    break;
                case 0x12: // NEG
                    registers[instr.operand1] = -registers[instr.operand2];
                    break;
                case 0x13: // MOD
                    if (registers[instr.operand3] != 0) {
                        registers[instr.operand1] = registers[instr.operand2] % registers[instr.operand3];
                    }
                    break;
            }
        }
    }

    void VM::load_and_execute(const uint8_t* buffer, size_t size) {
        if (size < 8) return;
        // Check Magic: 0x53 0x57 0x41 0x52 0x4D
        if (buffer[0] != 0x53 || buffer[1] != 0x57 || buffer[2] != 0x41 || buffer[3] != 0x52 || buffer[4] != 0x4D) return;
        
        size_t offset = 8; // Skip header
        std::vector<Instruction> program;
        while (offset + 13 <= size) {
            Instruction instr;
            instr.opcode = buffer[offset];
            std::memcpy(&instr.operand1, &buffer[offset + 1], 4);
            std::memcpy(&instr.operand2, &buffer[offset + 5], 4);
            std::memcpy(&instr.operand3, &buffer[offset + 9], 4);
            program.push_back(instr);
            offset += 13;
        }
        execute(program);
    }

    int32_t VM::execute_xnor(int32_t a, int32_t b) { return !(a ^ b); }
    int32_t VM::execute_nand(int32_t a, int32_t b) { return !(a & b); }
    int32_t VM::execute_nor(int32_t a, int32_t b) { return !(a | b); }
    int32_t VM::execute_xor(int32_t a, int32_t b) { return a ^ b; }
    int32_t VM::execute_shl(int32_t a, int32_t b) { return a << b; }
    int32_t VM::execute_shr(int32_t a, int32_t b) { return a >> b; }
    int32_t VM::execute_rol(int32_t a, int32_t b) { return (a << b) | (static_cast<uint32_t>(a) >> (32 - b)); }
    int32_t VM::execute_ror(int32_t a, int32_t b) { return (static_cast<uint32_t>(a) >> b) | (a << (32 - b)); }
    int32_t VM::execute_neg(int32_t a) { return -a; }
    int32_t VM::execute_mod(int32_t a, int32_t b) { return a % b; }
}
