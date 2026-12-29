from header import encode_header
def test_header():
    header = encode_header(1, 1024)
    assert len(header) == 12
    assert header[0:4] == b'FLUX'
    assert header[4:6] == b'\x00\x01'
    assert header[6:8] == b'\x00\x01'
    assert header[8:12] == b'\x00\x00\x04\x00'
if __name__ == "__main__":
    test_header()
    print("Wire protocol test passed")
