import unittest
from codec import encode, decode

class TestCodec(unittest.TestCase):
    def test_roundtrip(self):
        data = b"hello world"
        encoded = encode(data)
        self.assertEqual(decode(encoded), data)

if __name__ == '__main__':
    unittest.main()
