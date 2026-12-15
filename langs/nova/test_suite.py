import unittest
from parser import parse
from runtime import evaluate

class TestNovaSuite(unittest.TestCase):
    def test_arithmetic(self):
        self.assertEqual(evaluate(parse("(+ 1 2)")), 3)
        self.assertEqual(evaluate(parse("(- 5 3)")), 2)
        self.assertEqual(evaluate(parse("(* 2 4)")), 8)

    def test_nested(self):
        self.assertEqual(evaluate(parse("(+ 1 (* 2 3))")), 7)

if __name__ == '__main__':
    unittest.main()
