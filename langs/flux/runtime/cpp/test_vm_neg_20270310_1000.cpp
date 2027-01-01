#include "vm.hpp"
#include <cassert>
#include <iostream>

int main() {
    VM vm;
    vm.push(10);
    vm.execute("NEG");
    assert(vm.pop() == -10);
    std::cout << "NEG test passed" << std::endl;
    return 0;
}
