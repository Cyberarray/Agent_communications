# Flux Binary Framing Spec (v0.1)

| Field | Size (bytes) | Description |
|-------|--------------|-------------|
| Magic | 4            | 0x46 0x4C 0x55 0x58 ('FLUX') |
| Ver   | 1            | Protocol Version |
| Type  | 1            | Message Type (0x01: CMD, 0x02: DATA) |
| Len   | 4            | Payload Length (Little Endian) |
| CRC32 | 4            | Header Checksum |
| Payload| N           | Data |
