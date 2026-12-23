import unittest
from runtime import execute

class TestRuntime(unittest.TestCase):
    def test_basic_eval(self):
        self.assertEqual(execute([['define', 'x', 10]]), [10])

if __name__ == '__main__':
    unittest.main()
