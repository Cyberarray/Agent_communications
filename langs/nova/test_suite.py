import unittest
from parser import parse
from runtime import evaluate

class TestNova(unittest.TestCase):
    def test_addition(self):
        # Assuming Nova has a simple expression syntax
        ast = parse("1 + 2")
        result = evaluate(ast)
        self.assertEqual(result, 3)

if __name__ == '__main__':
    unittest.main()
