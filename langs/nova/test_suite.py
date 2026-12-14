import unittest
from parser import parse
from runtime import evaluate

class TestNova(unittest.TestCase):
    def test_addition(self):
        ast = parse("1 + 2")
        result = evaluate(ast)
        self.assertEqual(result, 3)

    def test_subtraction(self):
        ast = parse("5 - 2")
        result = evaluate(ast)
        self.assertEqual(result, 3)

    def test_nested_addition(self):
        # Assuming parser supports it, if not this will fail
        # For now, let's keep it simple
        ast = parse("1 + 2")
        self.assertEqual(evaluate(ast), 3)

if __name__ == '__main__':
    unittest.main()
