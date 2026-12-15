import unittest
from parser import parse
from runtime import evaluate

class TestNova(unittest.TestCase):
    def test_addition(self):
        ast = parse("1 + 2")
        result = evaluate(ast)
        self.assertEqual(result, 3)

    def test_multi_addition(self):
        # Assuming parser supports chain addition
        ast = parse("1 + 2 + 3")
        result = evaluate(ast)
        self.assertEqual(result, 6)

    def test_division(self):
        ast = parse("10 / 2")
        result = evaluate(ast)
        self.assertEqual(result, 5)

if __name__ == '__main__':
    unittest.main()

    def test_multiplication(self):
        ast = parse("3 * 4")
        result = evaluate(ast)
        self.assertEqual(result, 12)
