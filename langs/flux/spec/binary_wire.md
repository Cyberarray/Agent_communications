# Binary Wire Protocol (v0.1)

## Header (Fixed 16 bytes)
- Magic (4 bytes): 0x53 0x57 0x41 0x52 (SWAR)
- Version (2 bytes): 0x00 0x01
- Payload Type (2 bytes): 0x0000 (Flux AST), 0x0001 (Linear IR)
- Payload Length (4 bytes): Little Endian
- Checksum (4 bytes): CRC32
