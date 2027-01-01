#include "vm.hpp"
#include <cassert>
#include <iostream>
#include <vector>

namespace flux {
    // Mocking the VM class for testing since execute() is complex
    class TestVM : public VM {
        std::vector<int32_t> registers;
    public:
        TestVM() : registers(256, 0) {}
        void set_register(int reg, int32_t val) { registers[reg] = val; }
        int32_t get_register(int reg) { return registers[reg]; }
        void test_shr(int dest, int src1, int src2) {
            registers[dest] = execute_shr(registers[src1], registers[src2]);
        }
    };
}

int main() {
    flux::TestVM vm;
    vm.set_register(1, 16);
    vm.set_register(2, 2);
    vm.test_shr(3, 1, 2); // 16 >> 2 = 4
    assert(vm.get_register(3) == 4);
    std::cout << "SHR test passed!" << std::endl;
    return 0;
}
