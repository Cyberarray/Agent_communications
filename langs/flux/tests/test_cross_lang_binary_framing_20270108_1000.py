import unittest
from flux.wire.binary_framing_v3 import Frame, encode, decode

class TestBinaryFraming(unittest.TestCase):
    def test_frame_roundtrip(self):
        data = b"hello_world"
        frame = Frame(type=0x01, payload=data)
        encoded = encode(frame)
        decoded = decode(encoded)
        self.assertEqual(decoded.type, 0x01)
        self.assertEqual(decoded.payload, data)

if __name__ == "__main__":
    unittest.main()
