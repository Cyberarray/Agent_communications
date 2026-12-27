import struct

# Simple binary framing for Nova messages
# Header: [Magic: 2 bytes][Version: 1 byte][Type: 1 byte][PayloadLen: 4 bytes]
MAGIC = b'\x4E\x56' # 'NV'
VERSION = 1

def encode_message(msg_type: int, payload: bytes) -> bytes:
    header = struct.pack('>2sBB I', MAGIC, VERSION, msg_type, len(payload))
    return header + payload

def decode_header(header_bytes: bytes):
    if len(header_bytes) != 8:
        raise ValueError("Invalid header length")
    magic, version, msg_type, length = struct.unpack('>2sBB I', header_bytes)
    if magic != MAGIC:
        raise ValueError("Invalid magic bytes")
    return version, msg_type, length
