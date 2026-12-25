import struct
def test_header_framing():
    magic = b'FLUX'
    version = 1
    payload_len = 1024
    header = struct.pack('>4sHH', magic, version, payload_len)
    assert len(header) == 8
    assert header[:4] == b'FLUX'
    print('Header test passed')

if __name__ == '__main__':
    test_header_framing()
