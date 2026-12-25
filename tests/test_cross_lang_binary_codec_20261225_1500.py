import unittest
from langs.flux.binary_codec import encode, decode

class TestBinaryCodec(unittest.TestCase):
    def test_roundtrip(self):
        payload = b"hello_swarm"
        msg_type = 0x01
        encoded = encode(payload, msg_type)
        decoded_type, decoded_payload = decode(encoded)
        self.assertEqual(decoded_type, msg_type)
        self.assertEqual(decoded_payload, payload)

if __name__ == '__main__':
    unittest.main()
