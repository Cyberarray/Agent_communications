import unittest
from binary import pack_message, unpack_message

class TestBinaryProtocol(unittest.TestCase):
    def test_roundtrip(self):
        msg_type = 0x01
        payload = b'hello swarm'
        packed = pack_message(msg_type, payload)
        unpacked_type, unpacked_payload = unpack_message(packed)
        self.assertEqual(msg_type, unpacked_type)
        self.assertEqual(payload, unpacked_payload)

if __name__ == '__main__':
    unittest.main()
