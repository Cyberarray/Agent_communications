import unittest
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from langs.flux.ssa.lowering import lower_to_ssa

class TestSSALowering(unittest.TestCase):
    def test_basic_lowering(self):
        # AST for: x = 1 + 2
        ast = ('assign', 'x', ('binop', '+', ('num', 1), ('num', 2)))
        ssa_ir = lower_to_ssa(ast)
        # ssa_ir should be ['main:', 't1 := add 1, 2', 'x := mov t1']
        self.assertIn("t1 := add 1, 2", ssa_ir)
        self.assertIn("x := mov t1", ssa_ir)

if __name__ == '__main__':
    unittest.main()
