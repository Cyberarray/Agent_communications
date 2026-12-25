import struct

# Fixed-header: [Magic: 2 bytes][Version: 1 byte][PayloadLength: 4 bytes]
# Total: 7 bytes
HEADER_FORMAT = ">HBI"
HEADER_SIZE = struct.calcsize(HEADER_FORMAT)
MAGIC = 0x5357 # 'SW'

def encode(payload: bytes) -> bytes:
    header = struct.pack(HEADER_FORMAT, MAGIC, 1, len(payload))
    return header + payload

def decode(data: bytes):
    if len(data) < HEADER_SIZE:
        raise ValueError("Data too short")
    magic, version, length = struct.unpack(HEADER_FORMAT, data[:HEADER_SIZE])
    if magic != MAGIC:
        raise ValueError("Invalid magic")
    return version, data[HEADER_SIZE:HEADER_SIZE+length]
