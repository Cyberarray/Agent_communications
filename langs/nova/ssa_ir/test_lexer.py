import unittest
from .lexer import tokenize

class TestLexer(unittest.TestCase):
    def test_lexer(self):
        code = "ADD r1 r2 r3"
        tokens = tokenize(code)
        self.assertTrue(len(tokens) > 0)

if __name__ == '__main__':
    unittest.main()
