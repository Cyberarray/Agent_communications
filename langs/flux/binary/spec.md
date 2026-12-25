# Binary Wire Framing Specification (v0.1)

## Header
- Magic Byte: 0x53 (S)
- Version: 0x01
- Payload Length: 4 bytes (Big Endian)
- Intent ID: 2 bytes

## Payload
- Raw bytes as defined by the intent.
