import struct

MAGIC = b'\x46\x58'
VERSION = 1

def pack_message(msg_type, payload: bytes):
    header = struct.pack('<2sBB I', MAGIC, VERSION, msg_type, len(payload))
    return header + payload

def unpack_message(data: bytes):
    header = data[:8]
    magic, version, msg_type, length = struct.unpack('<2sBB I', header)
    if magic != MAGIC:
        raise ValueError("Invalid magic")
    return msg_type, data[8:8+length]
