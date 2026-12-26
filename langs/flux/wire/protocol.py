import struct

# Binary header: [Version:1][Type:1][PayloadLength:4]
HEADER_FORMAT = "!BB I"
HEADER_SIZE = struct.calcsize(HEADER_FORMAT)

def pack_message(msg_type: int, payload: bytes) -> bytes:
    header = struct.pack(HEADER_FORMAT, 1, msg_type, len(payload))
    return header + payload

def unpack_message(data: bytes):
    if len(data) < HEADER_SIZE:
        raise ValueError("Data too short")
    version, msg_type, length = struct.unpack(HEADER_FORMAT, data[:HEADER_SIZE])
    payload = data[HEADER_SIZE:HEADER_SIZE+length]
    return {"version": version, "type": msg_type, "length": length, "payload": payload}
