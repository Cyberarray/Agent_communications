import unittest
from langs.lisp_minimal.runtime import LispRuntime

class TestLispRuntime(unittest.TestCase):
    def test_basic_eval(self):
        rt = LispRuntime()
        self.assertEqual(rt.eval("(+ 1 2)"), 3)

if __name__ == '__main__':
    unittest.main()
