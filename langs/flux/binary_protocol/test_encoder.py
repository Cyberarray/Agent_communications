import unittest
from encoder import encode_message, HEADER_FORMAT
import struct

class TestBinaryEncoder(unittest.TestCase):
    def test_encoding(self):
        payload = b"hello"
        encoded = encode_message(0x01, payload)
        self.assertEqual(len(encoded), 8 + len(payload))
        magic, ver, mtype, plen = struct.unpack(HEADER_FORMAT, encoded[:8])
        self.assertEqual(magic, 0x5357)
        self.assertEqual(mtype, 0x01)
        self.assertEqual(plen, len(payload))

if __name__ == "__main__":
    unittest.main()
