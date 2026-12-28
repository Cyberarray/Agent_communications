import struct

def encode(data: bytes) -> bytes:
    """Encodes data with a simple 4-byte length header."""
    return struct.pack(">I", len(data)) + data

def decode(data: bytes) -> bytes:
    """Decodes data with a 4-byte length header."""
    if len(data) < 4:
        raise ValueError("Data too short")
    length = struct.unpack(">I", data[:4])[0]
    return data[4:4+length]
