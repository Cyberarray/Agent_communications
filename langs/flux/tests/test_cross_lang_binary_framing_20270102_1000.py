import unittest
from langs.flux.wire.binary_frame import encode_frame, decode_header

class TestBinaryFraming(unittest.TestCase):
    def test_frame_serialization(self):
        msg_type = 0x01
        payload = b"hello"
        serialized = encode_frame(msg_type, payload)
        header = decode_header(serialized[:10])
        # Header: [Magic: 2 bytes][Reserved: 2 bytes][Version: 1 byte][Type: 1 byte][PayloadLength: 4 bytes]
        # Unpacked: (0x534C, 0, 1, 0x01, 5)
        self.assertEqual(header[3], msg_type)
        self.assertEqual(header[4], len(payload))
        self.assertEqual(serialized[10:], payload)

if __name__ == '__main__':
    unittest.main()
