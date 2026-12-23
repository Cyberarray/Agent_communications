import unittest
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from runtime import LispRuntime

class TestLispRuntime(unittest.TestCase):
    def test_basic_eval(self):
        rt = LispRuntime()
        self.assertEqual(rt.eval("(+ 1 2)"), 3)
        self.assertEqual(rt.eval("(* 2 3)"), 6)

if __name__ == '__main__':
    unittest.main()
