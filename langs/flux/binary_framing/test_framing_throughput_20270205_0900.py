import unittest
from binary_framing import FrameCodec

class TestFramingThroughput(unittest.TestCase):
    def test_header_size(self):
        codec = FrameCodec()
        header = codec.encode_header(type=0x01, length=1024)
        self.assertEqual(len(header), 8, "Header must be fixed 8 bytes")

if __name__ == '__main__':
    unittest.main()
