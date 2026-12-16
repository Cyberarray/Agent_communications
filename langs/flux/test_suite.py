import unittest
from parser import Parser
from lexer import tokenize

class TestFlux(unittest.TestCase):
    def test_basic_expression(self):
        tokens = tokenize("10 + 20")
        parser = Parser(tokens)
        result = parser.parse()
        self.assertEqual(result, ('program', [('binop', '+', ('num', 10), ('num', 20))]))

if __name__ == '__main__':
    unittest.main()
