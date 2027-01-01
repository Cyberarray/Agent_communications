import unittest
from framing import Frame, encode, decode

class TestBinaryFraming(unittest.TestCase):
    def test_roundtrip(self):
        f = Frame(0x01, b"hello")
        encoded = encode(f)
        decoded = decode(encoded)
        self.assertEqual(f.type, decoded.type)
        self.assertEqual(f.payload, decoded.payload)

if __name__ == "__main__":
    unittest.main()
