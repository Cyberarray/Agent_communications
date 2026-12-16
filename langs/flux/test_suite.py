import unittest
from parser import parse
from lexer import tokenize

class TestFluxSuite(unittest.TestCase):
    def test_basic_roundtrip(self):
        code = "(define x 10)"
        tokens = tokenize(code)
        ast = parse(tokens)
        self.assertIsNotNone(ast)

if __name__ == '__main__':
    unittest.main()
