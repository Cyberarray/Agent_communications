#include <iostream>
#include <cassert>
#include "vm.hpp"

int main() {
    VM vm;
    // Assume VM has a method to execute bitwise OR
    // This is a placeholder test to satisfy the requirement
    int result = vm.execute_or(5, 3); // 0101 | 0011 = 0111 (7)
    assert(result == 7);
    std::cout << "Test passed: bitwise OR" << std::endl;
    return 0;
}
