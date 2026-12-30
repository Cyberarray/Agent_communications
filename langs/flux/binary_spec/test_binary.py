import struct

def test_header_format():
    magic = b'\x46\x58'
    version = 1
    length = 1024
    flags = 0
    header = struct.pack('<2sB I B', magic, version, length, flags)
    assert len(header) == 8
    assert header[0:2] == b'\x46\x58'
    print("Header format test passed")

if __name__ == "__main__":
    test_header_format()
