# Flux Binary Wire Protocol (v0.1)

## Header (8 bytes)
- Magic Number: 0x46 0x4C 0x55 0x58 (4 bytes)
- Version: 0x01 (1 byte)
- Message Type: 0x01 (1 byte)
- Payload Length: 0x00 0x00 (2 bytes, little-endian)

## Payload
- Variable length based on Payload Length field.
