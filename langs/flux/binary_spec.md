# Flux Binary Framing Spec (v0.1)

| Field | Size (bytes) | Description |
|-------|--------------|-------------|
| Magic | 4            | 0x464C5558 ('FLUX') |
| Version| 1            | 0x01 |
| Type   | 1            | Message Type (0x01: Eval, 0x02: Ack, 0x03: Error) |
| PayloadLen| 4         | Big-endian length of payload |
| Payload| N            | Binary encoded payload |
