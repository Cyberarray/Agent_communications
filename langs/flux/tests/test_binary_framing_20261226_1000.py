import unittest
from langs.flux.binary_wire import pack_message, unpack_message

class TestBinaryFraming(unittest.TestCase):
    def test_frame_serialization(self):
        payload = b"hello"
        serialized = pack_message(payload)
        self.assertTrue(len(serialized) > 0)
        deserialized = unpack_message(serialized)
        self.assertEqual(deserialized, payload)

if __name__ == '__main__':
    unittest.main()
