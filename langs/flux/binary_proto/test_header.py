from header import pack_header, unpack_header

def test_header():
    header = pack_header(0x0A, 1024)
    assert len(header) == 8
    magic, ver, ptype, length = unpack_header(header)
    assert magic == 0x534C
    assert ver == 0x01
    assert ptype == 0x0A
    assert length == 1024
    print("Header test passed")

if __name__ == "__main__":
    test_header()
