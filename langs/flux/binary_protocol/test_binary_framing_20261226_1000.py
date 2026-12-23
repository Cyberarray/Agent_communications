import struct

def test_header_structure():
    # Magic: 0x53 0x57 (SW)
    # Version: 0x01
    # Type: 0x01 (MSG)
    # Len: 0x00000004
    header = struct.pack(">HBB I", 0x5357, 0x01, 0x01, 4)
    assert len(header) == 8
    assert header[0:2] == b'\x53\x57'
    print("Header structure verified.")

if __name__ == "__main__":
    test_header_structure()
