import struct

def serialize(payload_type: int, data: bytes) -> bytes:
    header = struct.pack('<HHBB I', 0x4C46, 0x01, payload_type, len(data))
    return header + data

def deserialize(packet: bytes):
    magic, version, p_type, length = struct.unpack('<HHBB I', packet[:8])
    return p_type, packet[8:8+length]
