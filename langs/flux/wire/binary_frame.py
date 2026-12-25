"""
Binary Zero-Copy Wire Protocol for flux.
Header: [Magic: 2 bytes][Version: 1 byte][Type: 1 byte][PayloadLength: 4 bytes]
"""
import struct

MAGIC = b'\x53\x4C' # 'SL'
VERSION = 1

def encode_frame(msg_type: int, payload: bytes) -> bytes:
    header = struct.pack('>HHBB I', 0x534C, 0, VERSION, msg_type, len(payload))
    return header + payload

def decode_header(data: bytes):
    return struct.unpack('>HHBB I', data[:10])
