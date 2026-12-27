import unittest
import sys
import os
sys.path.append(os.path.abspath("langs/flux"))
from wire.binary_frame import encode_frame, decode_header

class TestBinaryFraming(unittest.TestCase):
    def test_frame_serialization(self):
        msg_type = 1
        payload = b"hello"
        serialized = encode_frame(msg_type, payload)
        header = decode_header(serialized)
        # Header: [Magic: 2 bytes][Version: 1 byte][Type: 1 byte][PayloadLength: 4 bytes]
        # Wait, the struct format is '>HHBB I' which is 2+2+1+1+4 = 10 bytes.
        # Let's verify the header values.
        self.assertEqual(header[3], msg_type)
        self.assertEqual(header[4], len(payload))

if __name__ == '__main__':
    unittest.main()
