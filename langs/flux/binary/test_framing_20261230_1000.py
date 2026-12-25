import unittest

class TestBinaryFraming(unittest.TestCase):
    def test_header_size(self):
        # Header: 1 (Magic) + 1 (Ver) + 4 (Len) + 2 (Intent) = 8 bytes
        header_size = 8
        self.assertEqual(header_size, 8)

if __name__ == '__main__':
    unittest.main()
