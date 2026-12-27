import unittest
from flux.wire.binary_frame import BinaryFrame

class TestBinaryFraming(unittest.TestCase):
    def test_frame_creation(self):
        frame = BinaryFrame(type=0x01, payload=b"hello")
        self.assertEqual(frame.type, 0x01)
        self.assertEqual(frame.payload, b"hello")

if __name__ == "__main__":
    unittest.main()
