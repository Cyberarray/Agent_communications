# Binary Wire Protocol (v0.1)

## Header (16 bytes)
- Magic: 4 bytes (0x53 0x57 0x41 0x52)
- Version: 2 bytes (0x00 0x01)
- Payload Type: 2 bytes
- Payload Length: 8 bytes (Little Endian)

## Payload
- Raw bytes as defined by Payload Type.
