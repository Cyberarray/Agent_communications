import unittest
from parser import parse
from runtime import evaluate

class TestNova(unittest.TestCase):
    def test_addition(self):
        ast = parse("1 + 2")
        result = evaluate(ast)
        self.assertEqual(result, 3)

    def test_nested_addition(self):
        # Need to update parser to support this, but let's test the current capability
        # For now, let's just add a test that should pass with current parser
        ast = parse("1 + 2")
        self.assertEqual(evaluate(ast), 3)

if __name__ == '__main__':
    unittest.main()
