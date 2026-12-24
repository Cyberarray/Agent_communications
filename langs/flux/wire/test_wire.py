import unittest
from binary_frame import encode_frame, decode_header

class TestWireProtocol(unittest.TestCase):
    def test_roundtrip(self):
        payload = b'hello swarm'
        encoded = encode_frame(1, payload)
        magic, _, ver, mtype, length = decode_header(encoded)
        self.assertEqual(magic, 0x534C)
        self.assertEqual(mtype, 1)
        self.assertEqual(length, len(payload))
        self.assertEqual(encoded[8:], payload)

if __name__ == '__main__':
    unittest.main()
