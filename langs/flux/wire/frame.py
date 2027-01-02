import struct

def frame_message(msg_type, payload: bytes):
    magic = b'\x53\x4C'
    version = b'\x01'
    msg_type_byte = bytes([msg_type])
    length = len(payload).to_bytes(4, byteorder='big')
    return magic + version + msg_type_byte + length + payload

def unframe_message(data: bytes):
    magic = data[0:2]
    version = data[2:3]
    msg_type = data[3]
    length = int.from_bytes(data[4:8], byteorder='big')
    payload = data[8:8+length]
    return msg_type, payload
