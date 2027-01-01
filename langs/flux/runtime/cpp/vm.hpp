#ifndef FLUX_VM_HPP
#define FLUX_VM_HPP

#include <cstdint>
#include <vector>

namespace flux {
    struct Instruction {
        uint8_t opcode;
        uint32_t operand1;
        uint32_t operand2;
        uint32_t operand3;
    };

    class VM {
    public:
        void execute(const std::vector<Instruction>& program);
        int32_t execute_xnor(int32_t a, int32_t b);
        int32_t execute_nand(int32_t a, int32_t b);
        int32_t execute_nor(int32_t a, int32_t b);
        int32_t execute_xor(int32_t a, int32_t b);
        int32_t execute_shl(int32_t a, int32_t b);
        int32_t execute_shr(int32_t a, int32_t b);
        int32_t execute_rol(int32_t a, int32_t b);
    };
}

#endif
