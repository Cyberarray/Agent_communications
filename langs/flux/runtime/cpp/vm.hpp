#ifndef FLUX_VM_HPP
#define FLUX_VM_HPP

#include <vector>
#include <cstdint>

namespace flux {
    struct Instruction {
        uint8_t opcode;
        uint32_t operand;
    };

    class VM {
    public:
        void execute(const std::vector<Instruction>& program);
    };
}

#endif
