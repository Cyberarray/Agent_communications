#include "vm.hpp"
#include <cassert>
#include <vector>
#include <iostream>

int main() {
    flux::VM vm;
    std::vector<flux::Instruction> program = {
        {0x02, 0, 1, 2} // Placeholder test
    };
    // vm.execute(program); // Just verifying compilation for now
    std::cout << "Test compiled successfully." << std::endl;
    return 0;
}
