# Flux Binary Framing Spec (v0.1)

## Header (8 bytes)
- Magic: 2 bytes (0x46 0x4C)
- Version: 1 byte
- Payload Type: 1 byte
- Payload Length: 4 bytes (Little Endian)

## Payload
- Raw binary data as defined by Payload Type.
