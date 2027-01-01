import unittest
from encoder import encode_message

class TestWireProtocol(unittest.TestCase):
    def test_encode_basic_message(self):
        msg = {"type": "ping", "payload": "hello"}
        encoded = encode_message(msg)
        self.assertTrue(len(encoded) > 0)
        self.assertIsInstance(encoded, bytes)

if __name__ == '__main__':
    unittest.main()
