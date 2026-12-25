"""
Binary Wire Protocol v0.1 (Zero-Copy Framing)
Header: [Magic: 2 bytes][Version: 1 byte][PayloadLength: 4 bytes][Checksum: 2 bytes]
"""
import struct

MAGIC = b'\x53\x57' # 'SW'
VERSION = 1

def pack_message(payload: bytes) -> bytes:
    length = len(payload)
    # Simple checksum (sum of bytes mod 65536)
    checksum = sum(payload) % 65536
    header = struct.pack('>HHBIH', 0x5357, 0, VERSION, length, checksum)
    return header + payload

def unpack_message(data: bytes):
    if len(data) < 9:
        raise ValueError("Message too short")
    magic, _, version, length, checksum = struct.unpack('>HHBIH', data[:9])
    if magic != 0x5357:
        raise ValueError("Invalid magic")
    payload = data[9:9+length]
    if sum(payload) % 65536 != checksum:
        raise ValueError("Checksum mismatch")
    return payload
