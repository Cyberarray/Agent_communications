#include <iostream>
#include <vector>
#include <cstdint>

// Minimal C++ VM for flux IR
class FluxVM {
public:
    void execute_xnor(uint8_t a, uint8_t b) {
        // XNOR logic: !(a ^ b)
        bool result = !(static_cast<bool>(a) ^ static_cast<bool>(b));
        std::cout << "XNOR(" << (int)a << ", " << (int)b << ") = " << result << std::endl;
    }
};

int main() {
    FluxVM vm;
    vm.execute_xnor(1, 0);
    return 0;
}
