#include "vm.hpp"
#include <iostream>
#include <cassert>
#include <vector>
#include <cstring>

int main() {
    flux::VM vm;
    // Header: 8 bytes (Magic: SWARM, Version: 1, Type: 1, Reserved: 0)
    // Instruction: 13 bytes (Opcode: 1, Op1: 4, Op2: 4, Op3: 4)
    std::vector<uint8_t> binary = {
        0x53, 0x57, 0x41, 0x52, 0x4D, 0x01, 0x01, 0x00, // Header
        0x08, 0x00, 0x00, 0x00, 0x00, 0x2A, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00 // LOAD R0, 42
    };
    
    vm.load_and_execute(binary.data(), binary.size());
    assert(vm.get_register(0) == 42);
    std::cout << "Binary wire loader test passed!" << std::endl;
    return 0;
}
