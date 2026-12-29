import unittest
import sys
import os
sys.path.append(os.path.abspath("langs"))
from flux.ssa.lowering import lower_to_ssa

class TestSSALowering(unittest.TestCase):
    def test_basic_lowering(self):
        # AST for x = 1 + 2
        ast = ('assign', 'x', ('binop', '+', ('num', 1), ('num', 2)))
        ssa = lower_to_ssa(ast)
        # ssa should be a list of strings
        self.assertTrue(any("t1 := add 1, 2" in line for line in ssa))
        self.assertTrue(any("x := mov t1" in line for line in ssa))

if __name__ == '__main__':
    unittest.main()
