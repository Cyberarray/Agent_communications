import unittest
import struct
from langs.flux.wire.binary_frame import encode_frame, decode_header

class TestBinaryFraming(unittest.TestCase):
    def test_frame_integrity(self):
        msg_type = 0x01
        payload = b"hello"
        encoded = encode_frame(msg_type, payload)
        
        header_data = encoded[:10]
        magic, _, version, decoded_type, length = decode_header(header_data)
        
        self.assertEqual(magic, 0x534C)
        self.assertEqual(decoded_type, msg_type)
        self.assertEqual(length, len(payload))
        self.assertEqual(encoded[10:], payload)

if __name__ == "__main__":
    unittest.main()
