import struct

# Simple binary framing: [4 bytes length][payload]
def encode(data: bytes) -> bytes:
    return struct.pack('>I', len(data)) + data

def decode(data: bytes) -> bytes:
    length = struct.unpack('>I', data[:4])[0]
    return data[4:4+length]
