import unittest
from langs.flux.wire.binary_framing_v3 import encode, decode

class TestBinaryFraming(unittest.TestCase):
    def test_roundtrip(self):
        payload = b"hello world"
        encoded = encode(payload)
        version, decoded = decode(encoded)
        self.assertEqual(version, 1)
        self.assertEqual(decoded, payload)

if __name__ == "__main__":
    unittest.main()
