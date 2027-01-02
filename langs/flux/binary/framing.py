import struct

MAGIC = b'\x53\x4C'
VERSION = 1

def pack_message(payload: bytes, msg_type: int) -> bytes:
    header = struct.pack('<2sBI B', MAGIC, VERSION, len(payload), msg_type)
    return header + payload

def unpack_message(data: bytes):
    magic, version, length, msg_type = struct.unpack('<2sBI B', data[:8])
    payload = data[8:8+length]
    return {'type': msg_type, 'payload': payload}
