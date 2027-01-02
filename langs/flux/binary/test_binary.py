from framing import pack_message, unpack_message

def test_roundtrip():
    payload = b'hello_world'
    msg_type = 1
    packed = pack_message(payload, msg_type)
    unpacked = unpack_message(packed)
    assert unpacked['payload'] == payload
    assert unpacked['type'] == msg_type

if __name__ == "__main__":
    test_roundtrip()
    print("Binary framing test passed.")
