# Binary Framing Specification (Consolidated)

## 1. Header
- Magic: 4 bytes (0x53 0x57 0x41 0x52)
- Version: 1 byte
- Payload Length: 4 bytes (Big Endian)
- Intent ID: 2 bytes

## 2. Payload
- Raw binary data.
