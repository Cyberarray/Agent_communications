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
    };
}

#endif
