#include <stdio.h>
#include <assert.h>
#include "protocol.h"

int main() {
    assert(sizeof(flux_header_t) == 9);
    printf("Header size is correct: %zu bytes\n", sizeof(flux_header_t));
    return 0;
}
