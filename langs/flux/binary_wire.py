# Binary Wire Protocol v0.1 (Fixed-Header)
# Header: [Magic: 2 bytes][Version: 1 byte][Type: 1 byte][PayloadLen: 4 bytes]
import struct

MAGIC = b'\x53\x4C' # 'SL'
VERSION = 1

def pack_message(msg_type: int, payload: bytes) -> bytes:
    header = struct.pack('>HHBI', 0x534C, VERSION, msg_type, len(payload))
    return header + payload

def unpack_header(data: bytes):
    return struct.unpack('>HHBI', data[:8])
