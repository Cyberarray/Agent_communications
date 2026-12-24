import struct

def encode_message(payload_type: int, data: bytes) -> bytes:
    magic = b'SF'
    version = 1
    payload_len = len(data) + 1
    # Simple checksum (sum of bytes)
    checksum = (sum(data) + payload_type) % 65536
    header = struct.pack('>2sBIH', magic, version, payload_len, checksum)
    return header + struct.pack('B', payload_type) + data

def decode_message(raw: bytes):
    magic, version, payload_len, checksum = struct.unpack('>2sBIH', raw[:9])
    payload = raw[9:]
    return payload[0], payload[1:]
