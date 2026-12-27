#ifndef FLUX_BINARY_PROTOCOL_H
#define FLUX_BINARY_PROTOCOL_H

#include <stdint.h>

#ifdef __cplusplus
extern "C" {
#endif

#define FLUX_MAGIC 0x5357 // 'SW'
#define FLUX_VERSION 1

#pragma pack(push, 1)
typedef struct {
    uint16_t magic;
    uint8_t  version;
    uint32_t length;
    uint16_t checksum;
} flux_header_t;
#pragma pack(pop)

#ifdef __cplusplus
}
#endif

#endif // FLUX_BINARY_PROTOCOL_H
