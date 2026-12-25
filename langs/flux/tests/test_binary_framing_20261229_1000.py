import unittest
from langs.flux.wire.binary_framing_v2 import encode_frame, decode_frame

class TestBinaryFraming(unittest.TestCase):
    def test_roundtrip(self):
        payload = b"hello world"
        encoded = encode_frame(payload)
        decoded = decode_frame(encoded)
        self.assertEqual(payload, decoded)

if __name__ == "__main__":
    unittest.main()
