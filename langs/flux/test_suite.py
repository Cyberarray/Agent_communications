import unittest
from parser import FluxParser
from lexer import FluxLexer

class TestFlux(unittest.TestCase):
    def test_basic_stack_op(self):
        lexer = FluxLexer("push 10")
        parser = FluxParser(lexer.tokenize())
        self.assertEqual(parser.parse(), ["PUSH", 10])

if __name__ == '__main__':
    unittest.main()
