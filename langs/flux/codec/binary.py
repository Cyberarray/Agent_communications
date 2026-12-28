import struct

# Binary framing: [Header: 4 bytes (magic) | 4 bytes (len) | Payload: N bytes]
MAGIC = b'FLUX'

def encode(data: bytes) -> bytes:
    return MAGIC + struct.pack('>I', len(data)) + data

def decode(buffer: bytes) -> bytes:
    if buffer[:4] != MAGIC:
        raise ValueError("Invalid magic")
    length = struct.unpack('>I', buffer[4:8])[0]
    return buffer[8:8+length]
