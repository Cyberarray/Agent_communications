import unittest
from protocol import pack_message, unpack_header

class TestWireProtocol(unittest.TestCase):
    def test_roundtrip(self):
        payload = b'hello world'
        packed = pack_message(0x01, payload)
        magic, ver, mtype, length = unpack_header(packed)
        self.assertEqual(magic, b'FLUX')
        self.assertEqual(ver, 1)
        self.assertEqual(mtype, 0x01)
        self.assertEqual(length, len(payload))
        self.assertEqual(packed[8:], payload)

if __name__ == '__main__':
    unittest.main()
