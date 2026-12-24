import unittest
import struct

class TestBinaryFraming(unittest.TestCase):
    def test_header_structure(self):
        # Mock header creation
        magic = b'SWAR'
        version = struct.pack('<H', 2)
        p_type = struct.pack('<H', 1)
        length = struct.pack('<I', 1024)
        checksum = struct.pack('<I', 0xDEADBEEF)
        
        header = magic + version + p_type + length + checksum
        self.assertEqual(len(header), 16)
        self.assertEqual(header[0:4], b'SWAR')
        self.assertEqual(struct.unpack('<H', header[4:6])[0], 2)

if __name__ == '__main__':
    unittest.main()
