import struct

def test_binary_header():
    magic = b'FLUX'
    version = 1
    payload_len = 10
    header = struct.pack('>4sBI', magic, version, payload_len)
    assert len(header) == 9
    assert header[0:4] == b'FLUX'
    print('Header test passed')

if __name__ == '__main__':
    test_binary_header()
