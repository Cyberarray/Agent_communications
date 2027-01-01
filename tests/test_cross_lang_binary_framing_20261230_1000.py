import unittest
from langs.flux.binary_wire import BinaryFrame

class TestBinaryFraming(unittest.TestCase):
    def test_header_serialization(self):
        frame = BinaryFrame(version=1, payload_len=10)
        self.assertEqual(frame.serialize_header(), b'\x01\x00\x00\x0A')

if __name__ == '__main__':
    unittest.main()
