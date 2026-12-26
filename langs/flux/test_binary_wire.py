from binary_wire import pack_message, unpack_message

def test_binary_wire():
    payload = b"hello world"
    packed = pack_message(payload)
    unpacked = unpack_message(packed)
    assert unpacked == payload
    print("Binary wire test passed")

if __name__ == '__main__':
    test_binary_wire()
