import struct

def frame_message(payload: bytes) -> bytes:
    magic = b'\x46\x4C'
    version = b'\x01'
    length = len(payload)
    header = magic + version + struct.pack('<I', length)
    # Simple checksum placeholder
    checksum = b'\x00\x00'
    return header + checksum + payload

if __name__ == "__main__":
    msg = b"hello_swarm"
    framed = frame_message(msg)
    print(f"Framed: {framed.hex()}")
