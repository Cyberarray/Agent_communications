import struct

# Fixed header: [Magic: 2 bytes][Version: 1 byte][Type: 1 byte][PayloadLen: 4 bytes]
# Total: 8 bytes
HEADER_FORMAT = ">HBB I"

def encode_message(msg_type: int, payload: bytes) -> bytes:
    magic = 0x5357 # 'SW'
    version = 1
    header = struct.pack(HEADER_FORMAT, magic, version, msg_type, len(payload))
    return header + payload
