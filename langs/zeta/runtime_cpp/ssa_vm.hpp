#pragma once
#include <vector>
#include <cstdint>

namespace zeta {
    enum class OpCode { ADD, SUB, LOAD, STORE, HALT };
    struct Instruction {
        OpCode op;
        int32_t arg1;
        int32_t arg2;
        int32_t dest;
    };

    class VM {
    public:
        void execute(const std::vector<Instruction>& program);
    };
}
