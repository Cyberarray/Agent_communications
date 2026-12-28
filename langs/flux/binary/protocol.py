# Binary Framing Protocol v1.0
# Fixed-header: [Magic: 2 bytes][Version: 1 byte][Type: 1 byte][Length: 4 bytes]
import struct

MAGIC = b'\x46\x4C' # 'FL'
VERSION = 1

def encode_frame(msg_type: int, payload: bytes) -> bytes:
    length = len(payload)
    header = struct.pack('>2sBB I', MAGIC, VERSION, msg_type, length)
    return header + payload

def decode_frame(data: bytes):
    if len(data) < 8:
        raise ValueError("Frame too short")
    magic, version, msg_type, length = struct.unpack('>2sBB I', data[:8])
    if magic != MAGIC:
        raise ValueError("Invalid magic")
    payload = data[8:8+length]
    return msg_type, payload
