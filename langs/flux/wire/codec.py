import struct

MAGIC = b'FLUX'
VERSION = 1

def encode(payload: bytes) -> bytes:
    header = MAGIC + struct.pack('>BI', VERSION, len(payload))
    return header + payload

def decode(data: bytes):
    if data[:4] != MAGIC:
        raise ValueError("Invalid Magic")
    version = data[4]
    length = struct.unpack('>I', data[5:9])[0]
    return data[9:9+length]
