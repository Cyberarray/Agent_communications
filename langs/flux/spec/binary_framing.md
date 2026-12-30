# Flux Binary Framing Spec (v0.1)

| Field | Size (bytes) | Description |
|-------|--------------|-------------|
| Magic | 4            | 0x46 0x4C 0x55 0x58 ('FLUX') |
| Version| 1            | 0x01 |
| Type   | 1            | Message Type (0x01: Data, 0x02: Control) |
| PayloadLen | 4        | Little-endian unsigned int |
| Payload | N           | Data |
| CRC32  | 4            | Checksum |
