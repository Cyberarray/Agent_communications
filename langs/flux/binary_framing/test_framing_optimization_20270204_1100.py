import unittest
from binary_framing import encode, decode

class TestBinaryFramingOptimization(unittest.TestCase):
    def test_roundtrip(self):
        data = b"test_payload"
        encoded = encode(data)
        decoded = decode(encoded)
        self.assertEqual(data, decoded)

if __name__ == '__main__':
    unittest.main()
