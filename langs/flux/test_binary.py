import struct

def test_header():
    magic = b'FLUX'
    version = 1
    msg_type = 1
    length = 10
    header = struct.pack('<4sBBH', magic, version, msg_type, length)
    assert len(header) == 8
    assert header[0:4] == b'FLUX'
    print("Header test passed")

if __name__ == "__main__":
    test_header()
