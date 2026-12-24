# Binary Zero-Copy Wire Protocol (v0.1)

## Header (Fixed 16 bytes)
- Magic (4 bytes): 0x53 0x57 0x41 0x52 (SWAR)
- Version (2 bytes): 0x00 0x01
- Payload Length (4 bytes, Little Endian)
- Intent ID (4 bytes)
- Flags (2 bytes)

## Payload
- Raw bytes following header.
