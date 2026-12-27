import unittest
from frame import encode_message, decode_header

class TestBinaryFrame(unittest.TestCase):
    def test_roundtrip(self):
        msg_type = 0x01
        payload = b'hello world'
        encoded = encode_message(msg_type, payload)
        header = encoded[:8]
        version, m_type, length = decode_header(header)
        self.assertEqual(m_type, msg_type)
        self.assertEqual(length, len(payload))
        self.assertEqual(encoded[8:], payload)

if __name__ == '__main__':
    unittest.main()
