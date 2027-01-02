#include <iostream>
#include <chrono>
#include "ssa_vm.hpp"

int main() {
    auto start = std::chrono::high_resolution_clock::now();
    // Simulate execution
    std::cout << "Running benchmark..." << std::endl;
    auto end = std::chrono::high_resolution_clock::now();
    std::chrono::duration<double> diff = end - start;
    std::cout << "Time: " << diff.count() << "s" << std::endl;
    return 0;
}
