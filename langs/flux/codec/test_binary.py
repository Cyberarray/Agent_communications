import unittest
from binary import encode, decode

class TestBinaryCodec(unittest.TestCase):
    def test_roundtrip(self):
        msg = b"hello swarm"
        self.assertEqual(decode(encode(msg)), msg)

if __name__ == '__main__':
    unittest.main()
