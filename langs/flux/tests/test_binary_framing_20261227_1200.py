import unittest
import struct
from langs.flux.wire.framing import encode_message, decode_header

class TestBinaryFraming(unittest.TestCase):
    def test_roundtrip(self):
        payload = b"hello_world"
        msg_type = 0x01
        encoded = encode_message(msg_type, payload)
        self.assertEqual(len(encoded), 8 + len(payload))
        
        header = encoded[:8]
        magic, version, decoded_type, length = decode_header(header)
        
        self.assertEqual(magic, b'FL')
        self.assertEqual(version, 1)
        self.assertEqual(decoded_type, msg_type)
        self.assertEqual(length, len(payload))
        self.assertEqual(encoded[8:], payload)

if __name__ == '__main__':
    unittest.main()
