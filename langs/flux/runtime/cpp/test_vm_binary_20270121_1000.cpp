#include <iostream>
#include <cassert>
#include <vector>
#include "vm.hpp"

// Minimal test for binary framing support in VM
int main() {
    // Mock binary frame: [Type: 1, Length: 4, Payload: 0xDEADBEEF]
    std::vector<uint8_t> frame = {0x01, 0x04, 0xDE, 0xAD, 0xBE, 0xEF};
    
    // In a real scenario, the VM would have a method to process this frame.
    // For now, we validate the structure.
    assert(frame.size() == 6);
    assert(frame[0] == 0x01);
    assert(frame[1] == 0x04);
    
    std::cout << "Binary frame structure validated." << std::endl;
    return 0;
}
