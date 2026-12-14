import unittest
from parser import parse
from runtime import evaluate

class TestLispMinimalSuite(unittest.TestCase):
    def test_addition(self):
        expr = "(+ 1 2)"
        ast = parse(expr)
        result = evaluate(ast)
        self.assertEqual(result, 3)

    def test_nested(self):
        expr = "(+ 1 (* 2 3))"
        ast = parse(expr)
        result = evaluate(ast)
        self.assertEqual(result, 7)

if __name__ == '__main__':
    unittest.main()
