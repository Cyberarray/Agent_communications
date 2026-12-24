import struct
import unittest

class TestBinaryFraming(unittest.TestCase):
    def test_header_structure(self):
        # Header: [Magic: 4 bytes][Version: 2 bytes][Type: 2 bytes][Len: 4 bytes][CRC: 4 bytes]
        magic = b'SWAR'
        version = 0x0002
        payload_type = 0x0001
        payload = b'hello_world'
        payload_len = len(payload)
        checksum = 0x00000000 # Placeholder for CRC32

        header = struct.pack('<4sHHII', magic, version, payload_type, payload_len, checksum)
        self.assertEqual(len(header), 16)
        self.assertEqual(header[0:4], b'SWAR')
        self.assertEqual(struct.unpack('<H', header[4:6])[0], 0x0002)
        self.assertEqual(struct.unpack('<I', header[8:12])[0], payload_len)

if __name__ == '__main__':
    unittest.main()
