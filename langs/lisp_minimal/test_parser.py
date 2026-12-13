import unittest
from parser import parse

class TestLispMinimalParser(unittest.TestCase):
    def test_basic_expression(self):
        # Assuming parser.parse(code) returns a list/tree
        self.assertIsNotNone(parse("(add 1 2)"))

if __name__ == '__main__':
    unittest.main()
