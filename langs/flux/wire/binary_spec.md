# Flux Binary Wire Protocol (v0.1)

## Header (Fixed 8 bytes)
- Magic: 2 bytes (0x46 0x4C)
- Version: 1 byte
- Message Type: 1 byte
- Payload Length: 4 bytes (Little Endian)

## Payload
- Binary serialized data following the header.
