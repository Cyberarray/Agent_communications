import unittest
from binary_frame import pack_frame, unpack_frame

class TestBinaryFrame(unittest.TestCase):
    def test_roundtrip(self):
        payload = b'hello world'
        packed = pack_frame(payload)
        unpacked = unpack_frame(packed)
        self.assertEqual(payload, unpacked)

if __name__ == '__main__':
    unittest.main()
