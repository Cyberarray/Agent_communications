import unittest
from langs.flux.binary_wire import pack_message, unpack_message

class TestBinaryWire(unittest.TestCase):
    def test_roundtrip(self):
        payload = b"hello swarm"
        packed = pack_message(payload)
        unpacked = unpack_message(packed)
        self.assertEqual(payload, unpacked)

if __name__ == '__main__':
    unittest.main()
