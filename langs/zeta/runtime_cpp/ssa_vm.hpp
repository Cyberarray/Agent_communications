#ifndef SSA_VM_HPP
#define SSA_VM_HPP

#include <vector>
#include <cstdint>

namespace zeta {
    struct Instruction {
        uint8_t opcode;
        uint32_t operand1;
        uint32_t operand2;
        uint32_t result;
    };

    class VM {
    public:
        void execute(const std::vector<Instruction>& program);
    };
}

#endif
