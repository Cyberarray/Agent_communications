from binary_codec import encode, decode

def test_codec():
    data = b'hello_world'
    msg_type = 0x01
    encoded = encode(data, msg_type)
    decoded_type, decoded_data = decode(encoded)
    assert decoded_type == msg_type
    assert decoded_data == data
    print("Codec test passed")

if __name__ == "__main__":
    test_codec()
