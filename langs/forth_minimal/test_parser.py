import unittest
from parser import parse

class TestParser(unittest.TestCase):
    def test_basic_parse(self):
        ast = parse(['10', '20', '+'])
        self.assertEqual(ast, ['push', 10, 'push', 20, 'add'])

if __name__ == '__main__':
    unittest.main()
