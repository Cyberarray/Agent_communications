import unittest
from framing import encode_message, decode_header

class TestFraming(unittest.TestCase):
    def test_roundtrip(self):
        payload = b'hello world'
        encoded = encode_message(1, payload)
        header = encoded[:8]
        magic, version, msg_type, length = decode_header(header)
        self.assertEqual(magic, b'FL')
        self.assertEqual(length, len(payload))
        self.assertEqual(encoded[8:], payload)

if __name__ == '__main__':
    unittest.main()
