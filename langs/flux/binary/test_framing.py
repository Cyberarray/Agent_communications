import unittest
from framing import encode_message, decode_header

class TestFraming(unittest.TestCase):
    def test_roundtrip(self):
        payload = b'hello'
        msg_type = 1
        encoded = encode_message(payload, msg_type)
        magic, ver, length, mtype = decode_header(encoded)
        self.assertEqual(magic, b'FL')
        self.assertEqual(length, 5)
        self.assertEqual(mtype, 1)

if __name__ == '__main__':
    unittest.main()
