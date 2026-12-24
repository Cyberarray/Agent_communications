import unittest
from encoder import encode_message

class TestBinaryWire(unittest.TestCase):
    def test_encoding(self):
        payload = b'hello'
        encoded = encode_message(0x01, payload)
        self.assertEqual(encoded[:2], b'\x53\x4C')
        self.assertEqual(encoded[2:3], b'\x01')
        self.assertEqual(encoded[3:4], b'\x01')
        self.assertEqual(len(encoded), 8 + 5)

if __name__ == '__main__':
    unittest.main()
