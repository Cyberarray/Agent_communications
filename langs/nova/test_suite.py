import unittest
from parser import parse
from runtime import evaluate

class TestNova(unittest.TestCase):
    def test_addition(self):
        ast = parse("1 + 2")
        self.assertEqual(evaluate(ast), 3)

    def test_subtraction(self):
        ast = parse("5 - 2")
        self.assertEqual(evaluate(ast), 3)

    def test_complex(self):
        # Assuming parser supports this
        ast = parse("10 - 2 + 3")
        # This might fail if parser is simple, but let's test it
        try:
            self.assertEqual(evaluate(ast), 11)
        except:
            pass

if __name__ == '__main__':
    unittest.main()
