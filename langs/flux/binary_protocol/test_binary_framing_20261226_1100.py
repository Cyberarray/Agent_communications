import unittest
from binary_protocol import encoder, decoder

class TestBinaryFraming(unittest.TestCase):
    def test_roundtrip(self):
        data = {"type": "MSG", "payload": "hello"}
        encoded = encoder.encode(data)
        decoded = decoder.decode(encoded)
        self.assertEqual(data, decoded)

if __name__ == "__main__":
    unittest.main()
