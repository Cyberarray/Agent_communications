import unittest
from header import MAGIC, VERSION

class TestBinaryFraming(unittest.TestCase):
    def test_header_constants(self):
        self.assertEqual(MAGIC, b'\x53\x4C')
        self.assertEqual(VERSION, 0x01)

if __name__ == '__main__':
    unittest.main()
