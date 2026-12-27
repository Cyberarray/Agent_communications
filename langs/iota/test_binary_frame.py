from binary_frame import encode, decode

def test_roundtrip():
    data = b'hello world'
    encoded = encode(data)
    assert decode(encoded) == data
    print("Roundtrip successful")

if __name__ == "__main__":
    test_roundtrip()
