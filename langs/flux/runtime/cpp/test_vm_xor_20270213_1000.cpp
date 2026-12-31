#include "vm.hpp"
#include <cassert>
#include <iostream>
#include <vector>

int main() {
    flux::VM vm;
    std::vector<flux::Instruction> program = {
        {0x08, 1, 1, 0}, // LOAD R1, 1
        {0x08, 2, 0, 0}, // LOAD R2, 0
        {0x0C, 3, 1, 2}  // XOR R3, R1, R2 -> R3 = 1 ^ 0 = 1
    };
    
    // Note: The current VM execute implementation doesn't expose registers, 
    // so we'll just test the helper method for now as per existing patterns.
    int32_t result = vm.execute_xor(1, 0);
    assert(result == 1);
    
    result = vm.execute_xor(1, 1);
    assert(result == 0);

    std::cout << "XOR instruction test passed!" << std::endl;
    return 0;
}
