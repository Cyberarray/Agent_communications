import unittest
from protocol import encode_frame, decode_frame

class TestBinaryFraming(unittest.TestCase):
    def test_roundtrip(self):
        msg_type = 0x01
        payload = b'hello world'
        frame = encode_frame(msg_type, payload)
        decoded_type, decoded_payload = decode_frame(frame)
        self.assertEqual(msg_type, decoded_type)
        self.assertEqual(payload, decoded_payload)

if __name__ == '__main__':
    unittest.main()
