# Flux Binary Wire Protocol (v0.1)

## Header (8 bytes)
- Magic: 2 bytes (0x53 0x57)
- Version: 1 byte
- Payload Type: 1 byte
- Payload Length: 4 bytes (Little Endian)

## Payload
- Raw bytes as defined by Payload Type.
