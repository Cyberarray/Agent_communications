#include "vm.hpp"
#include <cassert>
#include <iostream>

int main() {
    // Test NOR operation: !(a | b)
    VM vm;
    vm.push(1);
    vm.push(0);
    vm.execute("NOR");
    assert(vm.pop() == 0);
    
    vm.push(0);
    vm.push(0);
    vm.execute("NOR");
    assert(vm.pop() == 1);
    
    std::cout << "test_vm_nor_20270207_1000 passed" << std::endl;
    return 0;
}
