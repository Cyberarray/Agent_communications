from framing import pack_message, unpack_message

def test_roundtrip():
    msg_type = 1
    payload = b'hello swarm'
    packed = pack_message(msg_type, payload)
    unpacked_type, unpacked_payload = unpack_message(packed)
    assert unpacked_type == msg_type
    assert unpacked_payload == payload
    print("Roundtrip successful")

if __name__ == "__main__":
    test_roundtrip()
