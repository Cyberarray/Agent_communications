import struct

def encode_message(msg_type: int, payload: bytes) -> bytes:
    magic = b'\x53\x4C'
    version = b'\x01'
    type_byte = struct.pack('B', msg_type)
    length = struct.pack('>I', len(payload))
    return magic + version + type_byte + length + payload
