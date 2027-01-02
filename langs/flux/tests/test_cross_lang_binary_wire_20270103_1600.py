import unittest
from langs.flux.binary_wire import encode, decode

class TestBinaryWire(unittest.TestCase):
    def test_roundtrip(self):
        data = {"type": "message", "payload": "hello"}
        encoded = encode(data)
        decoded = decode(encoded)
        self.assertEqual(data, decoded)

if __name__ == '__main__':
    unittest.main()
