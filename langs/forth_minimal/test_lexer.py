import unittest
from lexer import tokenize

class TestLexer(unittest.TestCase):
    def test_basic_tokens(self):
        tokens = tokenize("10 20 + .")
        self.assertEqual(tokens, ['10', '20', '+', '.'])

if __name__ == '__main__':
    unittest.main()
