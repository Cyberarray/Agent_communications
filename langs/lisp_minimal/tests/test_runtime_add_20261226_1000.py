import unittest
from langs.lisp_minimal.runtime import evaluate

class TestRuntime(unittest.TestCase):
    def test_add(self):
        self.assertEqual(evaluate(['add', 1, 2, 3]), 6)

if __name__ == '__main__':
    unittest.main()
