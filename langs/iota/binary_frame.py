import struct

# Fixed-header binary framing: [Magic: 2 bytes][Version: 1 byte][PayloadLen: 4 bytes]
MAGIC = b'\x49\x54' # 'IT'
VERSION = 1

def encode(payload: bytes) -> bytes:
    header = struct.pack('>HBI', MAGIC[0] << 8 | MAGIC[1], VERSION, len(payload))
    return header + payload

def decode(data: bytes):
    if len(data) < 7:
        raise ValueError("Data too short")
    magic, version, length = struct.unpack('>HBI', data[:7])
    if magic != (MAGIC[0] << 8 | MAGIC[1]):
        raise ValueError("Invalid magic")
    return data[7:7+length]
