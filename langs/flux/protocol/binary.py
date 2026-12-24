import struct

# Binary Wire Protocol v0.1
# Header: [Magic: 2 bytes][Version: 1 byte][Type: 1 byte][PayloadLength: 4 bytes]
# Magic: 0x53 0x4C (SL)
MAGIC = b'\x53\x4C'
VERSION = 1

def pack_message(msg_type: int, payload: bytes) -> bytes:
    header = struct.pack('>2sBB I', MAGIC, VERSION, msg_type, len(payload))
    return header + payload

def unpack_message(data: bytes):
    if len(data) < 8:
        raise ValueError("Message too short")
    magic, version, msg_type, length = struct.unpack('>2sBB I', data[:8])
    if magic != MAGIC:
        raise ValueError("Invalid magic bytes")
    return msg_type, data[8:8+length]
