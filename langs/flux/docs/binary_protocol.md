# Flux Binary Wire Protocol (v0.1)

## Header (8 bytes)
- Magic: 2 bytes (0x46 0x58)
- Version: 1 byte (0x01)
- Payload Type: 1 byte
- Payload Length: 4 bytes (Little Endian)

## Payload
- Raw bytes as defined by Payload Type.
