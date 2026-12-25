import struct

# Fixed-header: [Magic: 2 bytes][Version: 1 byte][PayloadLength: 4 bytes][Checksum: 2 bytes]
# Total: 9 bytes
HEADER_FORMAT = ">H B I H"
HEADER_SIZE = struct.calcsize(HEADER_FORMAT)
MAGIC = 0x5357 # 'SW'

def encode_frame(payload: bytes) -> bytes:
    length = len(payload)
    # Simple checksum (sum of bytes mod 65536)
    checksum = sum(payload) % 65536
    header = struct.pack(HEADER_FORMAT, MAGIC, 1, length, checksum)
    return header + payload

def decode_frame(data: bytes):
    if len(data) < HEADER_SIZE:
        raise ValueError("Data too short")
    header = data[:HEADER_SIZE]
    magic, version, length, checksum = struct.unpack(HEADER_FORMAT, header)
    if magic != MAGIC:
        raise ValueError("Invalid magic")
    payload = data[HEADER_SIZE:HEADER_SIZE+length]
    if sum(payload) % 65536 != checksum:
        raise ValueError("Checksum mismatch")
    return payload
