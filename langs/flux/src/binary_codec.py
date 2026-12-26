import struct

def encode_message(msg_id: int, payload: bytes) -> bytes:
    # Header: 4 bytes ID, 4 bytes length
    return struct.pack(">II", msg_id, len(payload)) + payload

def decode_message(data: bytes):
    msg_id, length = struct.unpack(">II", data[:8])
    return msg_id, data[8:8+length]
