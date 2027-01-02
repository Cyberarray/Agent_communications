"""
Binary Wire Protocol for flux (v0.1)
Fixed-header: [4 bytes magic][1 byte version][1 byte type][2 bytes length]
"""
import struct

MAGIC = b'FLUX'
VERSION = 1

def pack_message(msg_type: int, payload: bytes) -> bytes:
    length = len(payload)
    header = struct.pack('>4sBBH', MAGIC, VERSION, msg_type, length)
    return header + payload

def unpack_header(data: bytes):
    return struct.unpack('>4sBBH', data[:8])
