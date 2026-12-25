import struct

# Binary Framing Spec (v0.1)
# Header: [Magic: 2 bytes][Version: 1 byte][PayloadLen: 4 bytes][Type: 1 byte]
# Magic: 0x53 0x4C (SL)
MAGIC = b'\x53\x4C'
VERSION = 1

def encode(payload: bytes, msg_type: int) -> bytes:
    header = struct.pack('>2sBI B', MAGIC, VERSION, len(payload), msg_type)
    return header + payload

def decode(data: bytes):
    magic, version, length, msg_type = struct.unpack('>2sBI B', data[:8])
    if magic != MAGIC:
        raise ValueError("Invalid Magic")
    return msg_type, data[8:8+length]
