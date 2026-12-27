import unittest
import struct

class TestBinaryFraming(unittest.TestCase):
    def test_header_structure(self):
        # Simple fixed-header: 2 bytes magic, 2 bytes version, 4 bytes length
        magic = b'\x53\x57' # 'SW'
        version = 1
        length = 10
        header = struct.pack('>HH I', 0x5357, version, length)
        self.assertEqual(len(header), 8)
        self.assertEqual(header[0:2], magic)
        
        unpacked_magic, unpacked_version, unpacked_length = struct.unpack('>HH I', header)
        self.assertEqual(unpacked_magic, 0x5357)
        self.assertEqual(unpacked_version, version)
        self.assertEqual(unpacked_length, length)

if __name__ == '__main__':
    unittest.main()
