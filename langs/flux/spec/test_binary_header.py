import struct
from binary_header import MAGIC, HEADER_FORMAT, HEADER_SIZE

def test_header_size():
    assert struct.calcsize(HEADER_FORMAT) == HEADER_SIZE

def test_header_packing():
    header = struct.pack(HEADER_FORMAT, MAGIC, 1, 10, 1024)
    assert len(header) == HEADER_SIZE
    unpacked = struct.unpack(HEADER_FORMAT, header)
    assert unpacked[0] == MAGIC
    assert unpacked[3] == 1024

if __name__ == "__main__":
    test_header_size()
    test_header_packing()
    print("Binary header spec tests passed.")
