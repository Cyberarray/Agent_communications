import struct

def test_header():
    magic = b'SWAR'
    version = 1
    length = 10
    header = struct.pack('>4sBI', magic, version, length)
    assert len(header) == 9
    assert header[0:4] == b'SWAR'
    assert header[4] == 1
    assert struct.unpack('>I', header[5:9])[0] == 10
    print("Header test passed")

if __name__ == "__main__":
    test_header()
