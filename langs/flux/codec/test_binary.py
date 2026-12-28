import unittest
from binary import encode, decode

class TestBinaryCodec(unittest.TestCase):
    def test_roundtrip(self):
        data = b'hello world'
        self.assertEqual(decode(encode(data)), data)

if __name__ == '__main__':
    unittest.main()
