import unittest
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from langs.flux.ssa.lowering import lower_to_ssa

class TestSSALowering(unittest.TestCase):
    def test_basic_lowering(self):
        # Simple test case for SSA lowering
        # AST representation: ('assign', 'x', ('binop', '+', ('num', 1), ('num', 2)))
        ast = ('assign', 'x', ('binop', '+', ('num', 1), ('num', 2)))
        ssa_result = lower_to_ssa(ast)
        
        # Expected: t1 = 1 + 2, x = t1
        self.assertIn("t1 = 1 + 2", ssa_result['ssa'])
        self.assertEqual(ssa_result['result'], "x = t1")

if __name__ == '__main__':
    unittest.main()
