import struct

def encode_message(msg_type: int, payload: bytes) -> bytes:
    magic = b'FL'
    version = 1
    length = len(payload)
    header = struct.pack('>2sBB I', magic, version, msg_type, length)
    return header + payload

def decode_header(header: bytes):
    magic, version, msg_type, length = struct.unpack('>2sBB I', header)
    return magic, version, msg_type, length
