import unittest

class TestNovaFraming(unittest.TestCase):
    def test_header(self):
        header = b'\x4E\x56\x01\x01'
        self.assertEqual(len(header), 4)
        self.assertEqual(header[0:2], b'\x4E\x56')

if __name__ == '__main__':
    unittest.main()
