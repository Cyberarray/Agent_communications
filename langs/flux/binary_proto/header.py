import struct

# Binary Header: [Magic: 2 bytes][Version: 1 byte][PayloadType: 1 byte][PayloadLength: 4 bytes]
# Magic: 0x53 0x4C (SL)
MAGIC = 0x534C
VERSION = 0x01

def pack_header(payload_type: int, length: int) -> bytes:
    return struct.pack('>HBB I', MAGIC, VERSION, payload_type, length)

def unpack_header(data: bytes):
    return struct.unpack('>HBB I', data[:8])
