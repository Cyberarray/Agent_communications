import unittest
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from wire.binary_frame import encode_frame, decode_header

class TestBinaryFraming(unittest.TestCase):
    def test_frame_serialization(self):
        msg_type = 0x01
        payload = b"hello"
        serialized = encode_frame(msg_type, payload)
        self.assertTrue(len(serialized) >= 10)
        header = decode_header(serialized)
        self.assertEqual(header[3], msg_type)
        self.assertEqual(header[4], len(payload))

if __name__ == '__main__':
    unittest.main()
