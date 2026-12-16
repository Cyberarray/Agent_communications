import unittest
from lexer import Lexer
from parser import Parser

class TestIota(unittest.TestCase):
    def test_basic_parse(self):
        code = "(define x 10)"
        lexer = Lexer(code)
        parser = Parser(lexer)
        ast = parser.parse()
        self.assertIsNotNone(ast)

if __name__ == '__main__':
    unittest.main()
