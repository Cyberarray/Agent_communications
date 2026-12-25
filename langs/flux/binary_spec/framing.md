# Flux Binary Wire Protocol (v0.1)

## Header (Fixed 16 bytes)
- Magic: 4 bytes (0x46 0x4C 0x55 0x58)
- Version: 2 bytes
- Payload Length: 4 bytes (Little Endian)
- Message Type: 2 bytes
- Flags: 4 bytes

## Payload
- Variable length, defined by Payload Length.
