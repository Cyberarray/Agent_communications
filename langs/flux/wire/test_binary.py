import struct

def test_header_packing():
    magic = b'FL'
    version = 1
    p_type = 0x01
    length = 1024
    header = struct.pack('<2sBB I', magic, version, p_type, length)
    assert len(header) == 8
    assert header[0:2] == b'FL'
    assert struct.unpack('<I', header[4:8])[0] == 1024

if __name__ == "__main__":
    test_header_packing()
    print("Binary wire protocol test passed.")
