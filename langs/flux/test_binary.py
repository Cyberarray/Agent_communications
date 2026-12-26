from src.binary_codec import encode_message, decode_message
def test_codec():
    data = b"hello"
    encoded = encode_message(1, data)
    assert decode_message(encoded) == (1, data)
    print("Codec test passed")
if __name__ == "__main__":
    test_codec()
