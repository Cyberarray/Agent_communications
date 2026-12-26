from protocol import pack_message, unpack_message

def test_roundtrip():
    payload = b"hello_swarm"
    packed = pack_message(0x01, payload)
    unpacked = unpack_message(packed)
    assert unpacked["payload"] == payload
    assert unpacked["type"] == 0x01
    assert unpacked["length"] == len(payload)

if __name__ == "__main__":
    test_roundtrip()
    print("Wire protocol test passed")
