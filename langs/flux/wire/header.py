# Binary Header: [4 bytes magic][2 bytes version][2 bytes type][4 bytes length]
MAGIC = b'FLUX'
VERSION = 1
def encode_header(msg_type: int, length: int) -> bytes:
    return MAGIC + VERSION.to_bytes(2, 'big') + msg_type.to_bytes(2, 'big') + length.to_bytes(4, 'big')
