import unittest

class TestBinaryFramingFlux(unittest.TestCase):
    def test_header_length(self):
        header = b'\x01\x00\x00\x08'
        self.assertEqual(len(header), 4)
        self.assertTrue(header.startswith(b'\x01'))

if __name__ == '__main__':
    unittest.main()
