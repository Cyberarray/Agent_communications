from codec import serialize, deserialize

def test_roundtrip():
    data = b"hello world"
    packet = serialize(1, data)
    p_type, p_data = deserialize(packet)
    assert p_type == 1
    assert p_data == data
    print("Roundtrip successful")

if __name__ == "__main__":
    test_roundtrip()
