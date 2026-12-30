import unittest
import struct

class TestBinaryFraming(unittest.TestCase):
    def test_header_structure(self):
        # Define a compact 8-byte header: [Magic:2][Version:1][Type:1][PayloadLen:4]
        magic = 0x5357 # 'SW'
        version = 0x01
        msg_type = 0x0A
        payload_len = 1024
        header = struct.pack('>HBB I', magic, version, msg_type, payload_len)
        self.assertEqual(len(header), 8)
        unpacked = struct.unpack('>HBB I', header)
        self.assertEqual(unpacked, (magic, version, msg_type, payload_len))

if __name__ == '__main__':
    unittest.main()
