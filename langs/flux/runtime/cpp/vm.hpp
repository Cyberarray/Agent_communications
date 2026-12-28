#ifndef FLUX_VM_HPP
#define FLUX_VM_HPP

#include <vector>
#include <cstdint>
#include <unordered_map>

namespace flux {
    enum Opcode : uint8_t {
        OP_LOAD = 0x01,
        OP_ADD = 0x02,
        OP_BR = 0x03,
        OP_HALT = 0x00
    };

    struct Instruction {
        uint8_t opcode;
        uint32_t operand1;
        uint32_t operand2;
    };

    class VM {
    public:
        void execute(const std::vector<Instruction>& program);
    private:
        std::unordered_map<uint32_t, int32_t> registers;
    };
}

#endif
