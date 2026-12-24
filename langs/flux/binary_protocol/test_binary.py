from framing import encode_message, decode_message

def test_roundtrip():
    data = b"hello_swarm"
    encoded = encode_message(1, data)
    ptype, pdata = decode_message(encoded)
    assert ptype == 1
    assert pdata == data
    print("Roundtrip successful")

if __name__ == "__main__":
    test_roundtrip()
