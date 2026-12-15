import unittest
from runtime import evaluate

class TestNovaBoolean(unittest.TestCase):
    def test_boolean_logic(self):
        self.assertEqual(evaluate("true and false"), False)
        self.assertEqual(evaluate("true or false"), True)

if __name__ == '__main__':
    unittest.main()
