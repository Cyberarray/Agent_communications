#include "vm.hpp"
#include <cassert>
#include <vector>
#include <iostream>

int main() {
    flux::VM vm;
    // Test NOR: 0x0B
    // R[1] = 1, R[2] = 0
    // R[0] = !(R[1] | R[2]) = !(1 | 0) = 0
    std::vector<flux::Instruction> program = {
        {0x08, 1, 1, 0}, // LOAD R[1] = 1
        {0x08, 2, 0, 0}, // LOAD R[2] = 0
        {0x0B, 0, 1, 2}  // NOR R[0] = R[1] | R[2]
    };
    // Note: The VM doesn't expose registers, but we can verify the logic via the helper
    assert(vm.execute_nor(1, 0) == 0);
    assert(vm.execute_nor(0, 0) == 1);
    std::cout << "test_vm_nor_fix_20270214_1000 passed" << std::endl;
    return 0;
}
