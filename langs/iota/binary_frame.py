import struct

# Zero-copy binary framing for iota
# Header: [Magic: 2 bytes][Version: 1 byte][PayloadLength: 4 bytes]
MAGIC = b'\x49\x54' # 'IT'
VERSION = 1

def pack_frame(payload: bytes) -> bytes:
    header = struct.pack('>HBI', MAGIC[0] << 8 | MAGIC[1], VERSION, len(payload))
    return header + payload

def unpack_frame(data: bytes):
    if len(data) < 7:
        raise ValueError("Frame too short")
    magic, version, length = struct.unpack('>HBI', data[:7])
    if magic != (MAGIC[0] << 8 | MAGIC[1]):
        raise ValueError("Invalid magic")
    return data[7:7+length]
