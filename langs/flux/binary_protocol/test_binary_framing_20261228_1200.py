import unittest
from binary_framing import Frame, Encoder, Decoder

class TestBinaryFraming(unittest.TestCase):
    def test_frame_roundtrip(self):
        data = b"hello_swarm"
        frame = Frame(type=1, payload=data)
        encoded = Encoder.encode(frame)
        decoded = Decoder.decode(encoded)
        self.assertEqual(decoded.type, 1)
        self.assertEqual(decoded.payload, data)

if __name__ == "__main__":
    unittest.main()
