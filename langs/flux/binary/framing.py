"""
Zero-copy binary framing for flux messages.
Header: [Magic: 2 bytes][Version: 1 byte][PayloadLength: 4 bytes][Type: 1 byte]
"""
import struct

MAGIC = b'\x46\x4C' # 'FL'
VERSION = 1

def encode_message(payload: bytes, msg_type: int) -> bytes:
    header = struct.pack('>2sB I B', MAGIC, VERSION, len(payload), msg_type)
    return header + payload

def decode_header(data: bytes):
    return struct.unpack('>2sB I B', data[:8])
