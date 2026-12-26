import unittest
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from wire.binary_framing_v3 import encode, decode

class TestBinaryFraming(unittest.TestCase):
    def test_roundtrip(self):
        data = b"hello_world_payload"
        encoded = encode(data)
        version, decoded = decode(encoded)
        self.assertEqual(version, 1)
        self.assertEqual(decoded, data)

if __name__ == '__main__':
    unittest.main()
